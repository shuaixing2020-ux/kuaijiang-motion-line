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

## 逐屏转场（每屏自带机制，替代"闪一下换屏"）

常驻三层适合"同一种节奏反复用"，但连续 15 屏都用 iris 会显得机械。第二层做法是**在 `trans(i, prev, next, dprev, tnext)` 里为每个切点指定独立机制**：新屏从旧屏的某个具体元素里长出来，观众能看出"这一屏是从哪来的"。

### M1 爆点 / 缩点（元素塌缩 → 新屏炸开）

旧屏文字整体 `scale:.14 + opacity:0 + blur(6px)` 缩成一个点，新屏由自身 `scale:0.2→1` 或 `#hand` 圆点从该点放大。

```js
tl.to("#s01 .tx",{scale:.14,opacity:0,filter:"blur(6px)",duration:.24,ease:"power3.in"}, tn-.28);
tl.set("#hand",{x:512,y:938,width:520,height:360,borderRadius:180,backgroundColor:"#FFE94A",opacity:0}, tn-.30);
tl.to ("#hand",{x:526,y:948,width:26,height:26,borderRadius:13,opacity:.75,duration:.26,ease:"power3.in"}, tn-.30);
tl.to ("#hand",{opacity:0,duration:.10,ease:"none"}, tn+.02);   // 必须收尾，否则亮点留一整集
```

### M2 整屏位移（上移 / 左移 = 新屏从下/右顶上来）

```js
tl.set("#s09",{zIndex:4}, tn-.38);        // 旧屏抬到上层
tl.set("#s10",{opacity:1,y:0}, tn-.36);   // 新屏先铺满
tl.to ("#s09",{y:-1920,duration:.34,ease:"power2.in"}, tn-.36);
tl.set("#s09",{opacity:0}, tn-.02);
```

**反向移动会露底**：旧屏上移、新屏同时从下方位移会露出黑底。正确做法是"上层滑走露出已经铺好的下层"——新屏先在原位 `opacity:1`，只让旧屏动。

### M3 甩镜（blur + 反向位移）

旧屏 `x:-1080 + blur(16px)`，新屏 `x:1080 → 0`。位移量取整屏宽，别用 100%。

### M4 抓取入画（画中画随转场生长）

`#hand` 从满屏色块缩成目标画中画矩形的位置与尺寸，落点即 `.pip` 的位置：

```js
tl.set("#hand",{x:0,y:540,width:1080,height:880,borderRadius:0,backgroundColor:"#3A0C2A",opacity:.95}, tn-.30);
tl.to ("#hand",{x:700,y:596,width:320,height:180,borderRadius:10,opacity:0,duration:.32,ease:"power3.inOut"}, tn-.30);
tl.set("#s07",{opacity:1,scale:.36,x:300,y:520}, tn-.04);
tl.to ("#s07",{scale:1,x:0,y:0,duration:.40,ease:"expo.out"}, tn-.04);   // 从画中画位置长成满屏
```

### M5 撕裂（上下双片反向）

`#rip .top/.bot` 是同一张当前帧的上下两半，切点处向左右撕开 320 px，中间露出新屏，然后两片 `opacity:0`。

### M6 字心 iris（从某个字母的圈里钻出去）

```js
tl.set("#s03",{opacity:1,clipPath:"circle(0px at 540px 1190px)"}, tn-.06);
tl.to ("#s03",{clipPath:"circle(980px at 540px 1190px)",duration:.46,ease:"power3.out"}, tn-.06);
tl.set("#s03",{clipPath:"circle(980px at 540px 1190px)"}, tn+.44);   // 复位成覆盖全屏
```

圆心落在"NO"里那个 O 的位置，视觉上就是新画面从字母里涌出来。**`clip-path` 里 `%` 与 `at Xpx` 混写会让 GSAP 直接跳终值（补间失效），必须全用 px**。

### M7 宫格翻转（12 块对角翻面）

新屏先 `opacity:1` 铺底，`#grid` 显示 12 个色块，逐块 `rotateY:-96`（`stagger .022`）翻走，翻走的顺序即"从哪来"的擦拭方向。

### M8 情绪条拉满（色块当遮罩用）

`#hand` 从元素尺寸（如 1080×300 的波形条）扩到满屏，同时 `#spd` 速度线横扫，新屏 `scale:1.14→1` 顶进来，最后色块 `opacity:0`。

### 字模：26 套 + 落定动作

字效库按"进场方式"分组：`flip3d / maskUp / squeeze / popOut / fall / burst / slash / driftZ / fillWipe / typewriter / flyInWithTwist / decoderFade / bulletTrain / evaporate / bloomFlower / pinwheel / radialFlare / chasingStrokes / warp98 / rubber / boiling / ripple / stamp / flicker / unfold / rollDown`。一屏只用一套主角。

进场结束后**必须有落定动作**，否则字"落到位就死"，像 PPT：

| 代号 | 动作 | 时长 | 用在 |
| --- | --- | --- | --- |
| B1 | `scale 1→1.06→1`（余震） | .12/.26 | 陈述句、数字屏 |
| B2 | 逐字 `y:-5→0`（余波） | .10/.18 | 短句、金句 |
| B3 | `scale 1→1.015` yoyo（呼吸） | 1.0 | 长定格屏 |
| B4 | `brightness 1→1.8→1`（高光扫） | .12/.24 | 关键词着色屏 |

B3 的 `duration` 必须让 `2×duration` 落在屏时长内（1.3 s 会把总时长顶出去，1.0 s 安全）。

### 逐屏转场的坑（都踩过）

| 现象 | 原因 | 修法 |
| --- | --- | --- |
| 转场完全没生效、16 屏同时可见 | `trans()` 里拼选择器时漏了 `#`（`"@P"` → `"s01"`），GSAP 静默忽略 | 进入函数先 `ps, ns = "#"+ps, "#"+ns` |
| 幕布"缩小"不像钻进去 | 用 `#trWipe` 常驻层做 iris 时只盖不露 | 改成对新屏本身做 `clip-path` 展开 |
| `clip-path` circle 直接跳终值 | `circle(0% at 50% 62%)` 混单位 | 全 px：`circle(0px at 540px 1190px)` |
| 切完露一条黑缝 | 双屏反向移动 | 上层滑走，下层先铺满（M2） |
| 转场顶部/底部有亮条残留 | `#hand` 只做了 `to(opacity)` 没 `set` 复位 | 末尾 `tl.to(#hand,{opacity:0,duration:.10})` |
| 字比画面晚半拍才出现 | 字效与转场同帧启动被打断 | 字效起点 = 切点 + .10~.12 s |
| lint 报 `gsap_non_transform_motion` | tween 了 `left/top` | 形变层一律用 `x/y/width/height`，`width/height` 可 tween |

### 蒙太奇纪律

- 15 个切点不重复同一机制；同一机制在一集里最多 2 次，且间隔 ≥3 屏。
- 每个切点都要能回答"这一屏从哪来"：从点里、从洞里、从下往上、从画中画、从裂缝里。
- 转场只在切点前后 0.3–0.5 s 内发生，屏内其余时间是"读字时间"，不要全程都在动。
- 加画中画时，画中画必须与主屏内容不同源（Same-shot 会让人以为是叠错了）。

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
