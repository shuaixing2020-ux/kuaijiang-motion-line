# 场景代码契约（hyperframes / OpenMotion 原生场景）

## 结构

一个工程 = `index.html`（宿主）+ `compositions/sN-*.html`（场景）+ `assets/`（素材、字体、配音）。

```html
<div id="main" data-composition-id="main"
     data-start="0" data-duration="68" data-width="1080" data-height="1920" data-fps="30">

  <div id="s1-hook" data-composition-id="s1-hook"
       data-composition-src="compositions/s1-hook.html"
       data-start="0.00" data-duration="4.62"
       data-track-index="1" data-track-kind="graphics"
       data-width="1080" data-height="1920"></div>

  <audio id="a-vo1" data-composition-id="a-vo1" class="clip"
         src="assets/imported/vo1.wav"
         data-start="0.10" data-duration="4.272"
         data-track-index="11" data-volume="1"></audio>
</div>
```

- `data-start` 是**绝对时间**（相对整片 0 点），不是相对上一个片段。
- `data-track-index` 全工程唯一，音轨建议从 11 开始排，把 1–10 留给画面。
- `main` 的 `data-duration` 必须等于最后一个场景的结束时间。
- 场景内所有动画都写在一个 `paused` 的 gsap 时间轴里，注册到 `window.__timelines`。

```js
const tl = gsap.timeline({ paused: true });
tl.fromTo(".card", { scale: 1.05, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.5, ease: "power3.out" }, 0);
window.__timelines = { s1: tl };
```

## 六个坑（按发生频率排序）

### 1. 片段比宿主短 → 尾部黑场

宿主 `data-duration="9.44"`，里面的视频写 `data-duration="8"`，最后 1.4 秒就是纯黑。**改宿主时长后必须回头把所有片段时长对一遍**：

- 视频短了：延长 `data-duration`；源素材不够长，就降 `data-playback-rate`（0.75 / 0.5 / 0.45）把播放速度放慢来凑。
- 音频短了：把 `data-duration` 改成真实文件时长，不要留空。

验收手段：`ffmpeg -vf blackdetect=d=0.2:pix_th=0.10` 扫全片，命中即缺陷。

### 2. 同一元素多段 `fromTo` 抢帧

第二段补间如果没有 `immediateRender: false`，它会在时间轴 0 点先把元素设成目标值。

```js
tl.fromTo(".card", { scale: 1.05 }, { scale: 1, duration: 0.5 }, 0);
// 正确：接一条缓推，必须关掉立即渲染
tl.fromTo(".card", { scale: 1 }, { scale: 1.035, duration: 10.2, ease: "none", immediateRender: false }, 5.2);
```

### 3. 渐变字提前显形

父级用 `background: linear-gradient(...); -webkit-background-clip: text`，子级 `opacity: 0`，子级的字仍然会露出来（渐变是父级背景）。做法：把 `grad` 类直接挂到做动画的那个元素上。

### 4. 选择器与类名不一致

`.s3-bar1` vs `.s3-b1` 这种错不报错，只是那根柱子从第一帧就是满宽。写完补间就 grep 一遍类名。

### 5. 长定格像卡死

单镜头静止超过 5 秒，补一条 1 → 1.03 的缓推（`ease: "none"`，时长覆盖整个静止段）。不要用 `power` 缓动，缓动会让推近在开头就结束。

### 6. 视频稀疏关键帧导致预览卡

警告长这样：`Video "s4-video" has sparse keyframes (max interval: 2.04s)`。只影响编辑器里拖动预览，不影响导出；要治就预转一遍：

```sh
ffmpeg -i in.mp4 -c:v libx264 -r 30 -g 30 -keyint_min 30 -movflags +faststart -c:a copy out.mp4
```

## 字体

中文字体必须本地化并用 `@font-face` 声明，不要依赖在线字体（导出环境无网会掉字）：

```css
@font-face { font-family: "Noto Sans SC"; src: url("assets/fonts/xxx.otf"); font-weight: 900; }
```

黑体 900 做标题，500 做辅助行，不要用系统默认字重混排。

## 安全区

1080×1920：内容区 y ∈ [168, 1330]。角标（「官方样片」）贴在素材卡片左下角，字号 28–32。

## 自检

改完先本地抽帧，再谈导出：

```sh
hyperframes snapshot <projectDir> --at 1,12,20,33,45,55,62,67.9 --no-end --output /tmp/shots
```

看 `contact-sheet-*.jpg`，重点看：首帧不是黑、尾帧不是黑、每个切换点前后 2 帧文字没重叠、长定格段有微动。
