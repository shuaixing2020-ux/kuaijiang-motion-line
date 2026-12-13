#!/usr/bin/env node
/**
 * timeline 探针：lint 通过 ≠ 能渲染。用真实 Chromium 打开合成页，检查
 *   1) window.__timelines 是否注册、timeline 时长与补间数量是否合理
 *   2) 指定时刻目标元素的实际 opacity（屏幕是否真的显形）
 *   3) 页面是否抛错（拼错变量名 → timeline 整体不注册，成片只剩 CSS 静态层）
 *
 * 用法：
 *   node probe_timeline.cjs <index.html 绝对路径> <t1,t2,...> [--shots <outDir>]
 *
 * 依赖：puppeteer-core + 本机 Chrome。可用环境变量覆盖：
 *   CHROME_PATH   Chrome 可执行文件
 *   PUPPETEER_CORE  puppeteer-core 模块路径（默认从 openmotion 安装目录解析）
 *
 * 退出码：0 正常；2 页面报错或 timeline 未注册。
 */
const fs = require("fs");
const path = require("path");

const html = process.argv[2];
const times = (process.argv[3] || "1").split(",").map(Number).filter((n) => !Number.isNaN(n));
const shotIdx = process.argv.indexOf("--shots");
const shotDir = shotIdx > -1 ? process.argv[shotIdx + 1] : null;

if (!html || !fs.existsSync(html)) {
  console.error("用法: node probe_timeline.cjs <index.html> <t1,t2,...> [--shots dir]");
  process.exit(1);
}

const CHROME = process.env.CHROME_PATH || "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome";
const CORE = process.env.PUPPETEER_CORE ||
  path.join(process.env.HOME || "", ".local/share/openmotion/apps/0.2.1-cb890dd00f9de235/node_modules/puppeteer-core");
const puppeteer = require(CORE);

(async () => {
  const browser = await puppeteer.launch({
    executablePath: CHROME,
    headless: "new",
    args: ["--allow-file-access-from-files", "--autoplay-policy=no-user-gesture-required"],
  });
  const page = await browser.newPage();
  await page.setViewport({ width: 1080, height: 1920, deviceScaleFactor: 1 });

  const errors = [];
  page.on("console", (m) => {
    if (m.type() === "error") errors.push("CONSOLE " + m.text().slice(0, 300));
  });
  page.on("pageerror", (e) => errors.push("PAGEERROR " + e.message));

  await page.goto("file://" + path.resolve(html), { waitUntil: "load" });
  await new Promise((r) => setTimeout(r, 1200));

  const meta = await page.evaluate(() => {
    const tl = window.__timelines && window.__timelines.main;
    if (!tl) return { registered: false, hasGsap: typeof gsap };
    return {
      registered: true,
      duration: +tl.duration().toFixed(3),
      children: tl.getChildren(false, true, true).length,
      badTweens: tl.getChildren(false, true, true)
        .filter((c) => Number.isNaN(c.startTime()) || Number.isNaN(c.duration())).length,
      screens: [...document.querySelectorAll(".scr, .s1base")].map((el) => el.id),
    };
  });

  console.log(JSON.stringify(meta));
  if (!meta.registered) {
    console.log("!! timeline 未注册：页面脚本在注册前就抛错了，成片只会显示 CSS 静态层");
  }

  for (const t of times) {
    const state = await page.evaluate((t) => {
      const tl = window.__timelines.main;
      tl.pause();
      tl.seek(t);
      const on = [...document.querySelectorAll(".scr, .s1base")]
        .map((el) => ({ id: el.id, o: +(+getComputedStyle(el).opacity).toFixed(2) }))
        .filter((x) => x.o > 0.5);
      return { t, visible: on, texts: [...document.querySelectorAll(".scr .tx, .s1base .tx")].length };
    }, t);
    console.log(JSON.stringify(state));
    process.stdout.write("");
    if (shotDir) {
      fs.mkdirSync(shotDir, { recursive: true });
      await new Promise((r) => setTimeout(r, 320));
      await page.screenshot({ path: path.join(shotDir, `probe-${t}.png`) });
    }
  }

  if (errors.length) {
    console.log("!! 页面错误：\n" + errors.slice(0, 6).join("\n"));
  }
  await browser.close();
  process.exit(!meta.registered || errors.length ? 2 : 0);
})().catch((e) => {
  console.error("probe failed:", e.message);
  process.exit(2);
});
