# 转场库：3 类常驻转场层 + 开源参考

B / C 模式不使用 CSS transition，也不在屏幕 div 上挂 `transition`。做法是**三个常驻转场层**（挂在宿主最外层、所有屏幕之上），由 timeline 在屏切点驱动。要点是**每个转场均须闭合**：扩张盖满后必须收回，否则整屏被遮住，成片看起来"卡在第一屏"。

## 层结构

```html
<div id="trWipe"></div>   <!-- 圆形遮罩：z-index 8 -->
<div id="trBar"></div>    <!-- 光条扫过：z-index 8 -->
<div id="trFlash"></div>  <!-- 白闪：z-index 9 -->
```

```css
#trWipe{position:absolute;inset:0;z-index:8;background:#FF2E93;clip-path:circle(0% at 50% 50%)}
#trFlash{position:absolute;inset:0;z-index:9;background:#fff;opacity:0}
#trBar{position:absolute;left:0;right:0;top:-360px;height:340px;z-index:8;
  background:linear-gradient(180deg,rgba(255,255,255,0),rgba(255,255,255,.95),rgba(255,255,255,0))}
```

屏幕层 `z-index:3`，文字层 `4`，HUD `6`，转场层 `8–9`。

## X01 圆形遮罩 iris（主转场，占比最高）

两段式：先扩张盖满旧屏，再收缩露出新屏。`tn` = 新屏起点。

```js
tl.set("#trWipe",{clipPath:"circle(0% at 50% 50%)"}, tn-0.40);
tl.to ("#trWipe",{clipPath:"circle(80% at 50% 50%)",duration:.30,ease:"power3.in"}, tn-0.40);
tl.to ("#trWipe",{clipPath:"circle(140% at 50% 50%)",duration:.12,ease:"power2.in"}, tn-0.10);
tl.to ("#trWipe",{clipPath:"circle(0% at 50% 50%)",duration:.30,ease:"power2.out"}, tn+0.02);
tl.set("#trWipe",{clipPath:"circle(0% at 50% 50%)"}, tn+0.34);   // 必须收尾置 0
```

最后一行 `tl.set` 是保险：没有它，遮罩会永久留在画面上。

## X02 白闪（落在重音上）

```js
tl.set("#trFlash",{opacity:.85}, tn-0.04);
tl.to ("#trFlash",{opacity:0,duration:.22}, tn);
```

白闪只给"数字落点 / boom 帧 / 揭晓帧"，一集 ≤5 次，多了廉价。

## X03 光条扫过（换镜头感）

```js
tl.set("#trBar",{y:0}, tn-0.20);
tl.to ("#trBar",{y:2280,duration:.38,ease:"power2.in"}, tn-0.20);
```

`y:2280` = 画高 1920 + 条高 340 + 余量，保证条完全出画，不需要额外复位。

## 排布纪律

- 三种转场按 `["wipe","flash","bar"]` 循环，同一集里不连续两次用同一种（对齐 S02 的"不得连用"）。
- 转场的视觉中点对齐卡点：`wipe` 中点 ≈ `tn-0.10`，`flash` 峰值 = `tn`，`bar` 出画 = `tn+0.18`。
- 转场时长总和 ≤ 0.7 s。屏内文字弹入必须在转场结束后开始，否则字被遮罩吃掉。

## 开源参考（可自称"482 种转场 / 100+ 字效"的出处）

| 来源 | 规模 | 许可 | 用途 |
| --- | --- | --- | --- |
| GL Transitions · `gl-transitions.com` | 482 个 shader 转场 / 61 位作者 | 自由许可（MIT 系） | 转场口径与形态参考：CircleIris / Cube / Shatter / GridFlip / Pixelize / CrossWarp / Doorway / GlitchMemories / Radial / Swirl |
| Animista · `animista.net` | 按需生成 CSS 动画 | 自由使用 | 入场/退场形态参考 |
| typemotion-art-text-animation · `github.com/YananLee/ae-text-animator` | 90+ 套 AE 风格字效预设 | 开源 | 字效口径与参数映射（typewriter / flyInWithTwist / decoderFade / bulletTrain / evaporate / bloomFlower / pinwheel / radialFlare / chasingStrokes / warp98 / rubber / boiling / ripple） |
| transition.css · `github.com/argyleink/transition.css` | 数十套 CSS 转场 | MIT | 轻量转场参考 |
| animate.css | 通用 CSS 动画集 | MIT | 兜底 |

**口径纪律**：口播说"转场 482 种""字效 100+ 套"时，实际工程里至少要有 3 类转场 + 18 套字效落地，并在片尾脚注标注来源站点。不要把参考库的数量当成自己实现的数量写进画面以外的承诺（对齐 S05）。
