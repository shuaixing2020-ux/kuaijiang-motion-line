# 文字动效库：18 套可轮换的字效

> 本文件是字效（T01–T19）；爆炸背层 / 前层（EX01–EX08）见 [explosion-fx.md](explosion-fx.md)。T15 光环炸开是字效，不等于 EX05 爆炸星芒。

**一条片子至少用 5 套，同类不得连续两屏。** 钩子用冲击类（T01/T12），中段叙述用位移类（T02/T03/T04），关键词用强调类（T07/T13），boom 用爆散/翻牌（T10/T08），结尾用扫光（T11）。

所有片段都是 paused GSAP timeline 里的一段，`t` = 该屏起点（秒）。

## 选型表

| ID | 名称 | 力度 | 适用 | 成本 |
| --- | --- | --- | --- | --- |
| T01 | 字符弹入 | 中 | 通用叙述，最稳 | 低 |
| T02 | 遮罩上推 | 中 | 一屏一句、字要"被抬出来" | 低 |
| T03 | 横向切片 | 强 | 切换镜头那一屏 | 中 |
| T04 | 词块斜切滑入 | 中 | 两行以内短句 | 低 |
| T05 | 打字机+光标 | 弱 | 只有钩子能用，一集最多 1 次 | 低 |
| T06 | 描边先出后填 | 强 | 大标题、"恭迎/封神"类 | 中 |
| T07 | 数字滚动 | 中 | 参数、百分比、排名 | 低 |
| T08 | 3D 翻牌 | 强 | 版本号、名字揭晓 | 中 |
| T09 | 故障抖动 | 强 | "出事了/翻车/被超越" | 低 |
| T10 | 由散到聚 | 强 | boom 帧 | 中 |
| T11 | 渐变扫光 | 中 | 结尾金句、CTA | 低 |
| T12 | 缩放冲击 | 强 | 第一屏钩子 | 低 |
| T13 | 关键词二次抖 | 弱 | 任意屏的关键词追加 | 低 |

## T01 字符弹入

```js
tl.from(q(".ch"), { y: 26, opacity: 0, scale: .92, rotateX: -40,
  duration: .34, ease: "back.out(2.2)", stagger: .055 }, t);
```

## T02 遮罩上推（每行一个 overflow:hidden 包层）

```js
// html: <div class="m"><span class="line">…</span></div>  .m{overflow:hidden}
tl.from(q(".m .line"), { yPercent: 108, duration: .58, ease: "expo.out", stagger: .08 }, t);
```

## T03 横向切片（同一句复制 3 份，各裁 1/3 高，错位滑入）

```js
// .sl{position:absolute;inset:0;clip-path:inset(0 0 66.6% 0)} 第二份 33.3%~66.6%，第三份 66.6%~100%
tl.from(q(".sl1"), { xPercent: -12, opacity: 0, duration: .42, ease: "power4.out" }, t)
  .from(q(".sl2"), { xPercent: 14, opacity: 0, duration: .42, ease: "power4.out" }, t + .06)
  .from(q(".sl3"), { xPercent: -8, opacity: 0, duration: .42, ease: "power4.out" }, t + .12)
  .set(q(".sl1,.sl3"), { opacity: 0 }, t + .46);   // 收束成一份干净的
```

## T04 词块斜切滑入

```js
tl.from(q(".wd"), { yPercent: 60, skewY: 6, opacity: 0, duration: .5,
  ease: "power3.out", stagger: .07 }, t);
```

## T05 打字机 + 光标（一集最多一次）

```js
const full = el.textContent; el.textContent = "";
tl.set(q(".caret"), { opacity: 1 }, t);
tl.to({ n: 0 }, { n: full.length, duration: Math.min(1.6, full.length * .06), ease: "none",
  onUpdate() { el.textContent = full.slice(0, Math.round(this.targets()[0].n)); } }, t)
  .to(q(".caret"), { opacity: 0, duration: .18, repeat: 4, yoyo: true }, t + .3);
```

## T06 描边先出后填

`-webkit-text-stroke` 不能补间 → 做两层：描边层先亮，填充层用 `clip-path` 从左揭开。

```js
tl.fromTo(q(".stro"), { opacity: 0 }, { opacity: 1, duration: .3 }, t)
  .fromTo(q(".fill"), { clipPath: "inset(0 100% 0 0)" },
                      { clipPath: "inset(0 0% 0 0)", duration: .7, ease: "power2.inOut" }, t + .22);
```

## T07 数字滚动

```js
tl.from({ v: 0 }, { v: target, duration: 1.1, ease: "power2.out",
  onUpdate() { node.textContent = Math.round(this.targets()[0].v).toLocaleString(); } }, t);
// 数字容器加 font-variant-numeric: tabular-nums，否则宽度抖动
```

## T08 3D 翻牌

```js
// 父层 perspective: 1000px；块 transform-style: preserve-3d
tl.from(q(".flip"), { rotateX: -92, opacity: 0, transformOrigin: "50% 0%",
  duration: .62, ease: "back.out(1.6)" }, t);
```

## T09 故障抖动

```js
tl.from(q(".line"), { opacity: 0, duration: .12 }, t)
  .to(q(".line"), { x: 3, skewX: 4, duration: .05, repeat: 5, yoyo: true,
    ease: "none", onStart() { q(".line").style.textShadow =
    "2px 0 #FF3B5C, -2px 0 #3CE0FF"; } }, t + .1)
  .set(q(".line"), { x: 0, skewX: 0 }, t + .46);
// 收尾必须清掉 RGB 分离的 text-shadow，否则整屏一直在闪
```

## T10 由散到聚（boom）

```js
tl.from(q(".ch"), { x: () => gsap.utils.random(-260, 260), y: () => gsap.utils.random(-180, 180),
  rotate: () => gsap.utils.random(-40, 40), scale: .4, opacity: 0,
  duration: .5, ease: "expo.out", stagger: { each: .012, from: "random" } }, t);
```

## T11 渐变扫光

```js
// .grad{background:linear-gradient(100deg,#FFC53D 0%,#fff 45%,#FFC53D 60%);
//       background-size:220% 100%; -webkit-background-clip:text; color:transparent}
tl.fromTo(q(".grad"), { backgroundPosition: "120% 0" },
                      { backgroundPosition: "-20% 0", duration: 1.5, ease: "power1.inOut" }, t);
```

## T12 缩放冲击

```js
tl.from(q(".big"), { scale: 1.55, opacity: 0, filter: "blur(14px)",
  duration: .42, ease: "expo.out" }, t)
  .to(q(".big"), { filter: "blur(0px)", duration: .2 }, t + .18);
```

## T13 关键词二次抖

```js
tl.to(q(".kw"), { scale: 1.14, duration: .1, yoyo: true, repeat: 1, ease: "power1.inOut" }, t + .55);
```

## 三条纪律

1. **一屏只有一个主角**：字效 + 窗口动效不要同时抢；字在弹的时候，素材只允许缓推。
2. **弹入必须在下一拍前结束**（126 BPM → 0.476s 内），否则和鼓点打架。
3. **同一套不能连用**：`T01 → T01` 会让观众立刻觉得"模板感"。轮换表：钩子 T12/T06 → 叙述 T01/T02/T04 → 转折 T03/T09 → 关键词 T07/T13 → boom T10/T08 → 结尾 T11；强情绪段用 T09/T14/T15/T16，转场帧用 T17/T18。

## T14 故障 RGB 抖动

```js
tl.from(q(".ch"), { opacity: 0, duration: .12 }, t);
for (let i = 0; i < 6; i++) tl.to(q(".ch"), { x: i % 2 ? -5 : 5, duration: .04, ease: "none" }, t + .10 + i * .07);
tl.to(q(".ch"), { x: 0, duration: .05, ease: "none" }, t + .52);
// 配合 .tw{text-shadow:-4px 0 #FF2E93, 4px 0 #00E5FF} 做红青分离
```

## T15 光环炸开 radialFlare

```js
tl.from(q(".ch"), { scale: 2.4, opacity: 0, filter: "blur(24px)", duration: .40, ease: "expo.out", stagger: .02 }, t)
  .set(q(".ch"), { filter: "none" }, t + .5);   // 与 T12 的区别：更大倍率 + 模糊起步，用于"炸开"而不是"砸下"
```

## T16 风车旋转 pinwheel

```js
tl.from(q(".ch"), { rotate: 210, scale: .4, opacity: 0, duration: .46, ease: "expo.out", stagger: .026 }, t);
```

## T17 蒸发 evaporate

```js
tl.from(q(".ch"), { opacity: 0, y: -46, filter: "blur(14px)", duration: .42, ease: "power2.out", stagger: .024 }, t)
  .set(q(".ch"), { filter: "none" }, t + .55);   // filter 必须收尾清掉，否则留下模糊
```

## T18 乱码聚拢 scramble

```js
tl.from(q(".ch"), { opacity: 0, y: 26, skewX: 14, duration: .3, ease: "power3.out",
  stagger: { each: .012, from: "center" } }, t);
```

## T19 色相旋转 hueRotate

```js
tl.from(q(".ch"), { opacity: 0, y: 40, filter: "hue-rotate(120deg)", duration: .44,
  ease: "power3.out", stagger: .026 }, t).set(q(".ch"), { filter: "none" }, t + .55);
```

## 参数写法（踩过的坑）

- **参数必须平铺**。不要写 `tl.from(sel, {from:{...}, dur:.34})`——GSAP 不认识 `from` 和 `dur` 两个键，paused timeline 里不报错、字效直接失效，只有抽帧才看得出来。
- 字效应写成字符串字典再拼进 `tl.from(sel, {%s}, t)`，并在生成器里 `assert fx in FX_JS`：拼错一个名字（如 `spiral`）会输出 `{None}`，整段脚本 `ReferenceError`，`window.__timelines` 不注册，成片只剩 CSS 静态层。
- `stagger` 可以传对象（`{each, from}`），但 `ease` 不能写成 `dur`。
- `.set(..., {filter:"none"})` 的收尾必须显式写；`from` 的滤镜在 tween 结束后不会自动回正常值。
