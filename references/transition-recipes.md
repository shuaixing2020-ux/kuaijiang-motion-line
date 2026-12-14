# 转场库：3 类常驻转场层 + 开源参考

> 爆炸 / 突发层不是转场层，见 [explosion-fx.md](explosion-fx.md)；转场层继续按本文闭合。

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


### M9 立体切片（3D 翻片 + 六条切带，四种方向轮换）

比 M2 位移更有"立体感"：整屏当成一张卡片绕轴翻进来，同时六条彩色切带依次翻开，形成"这一屏是从上面/右边翻过来的"的交代。**同一集里要换轴换向**，否则六次都一样。

```js
// variant: 3=上方翻落 9=右侧翻入 12=下方翻起 16=左侧翻入
tl.set("#s03",{zIndex:3}, tn-0.30);
tl.to ("#s03",{scale:.90,opacity:0,duration:.30,ease:"power2.in"}, tn-0.30);
tl.set("#s04",{opacity:1,rotateX:-86,scale:1.10,transformPerspective:1500,transformOrigin:"50% 0%"}, tn-0.32);
tl.to ("#s04",{rotateX:0,scale:1,duration:.42,ease:"power3.out"}, tn-0.32);
tl.set("#s04",{transformOrigin:"50% 50%"}, tn+0.12);      // 只复位 origin
for (let k=0;k<6;k++){
  tl.set(`#slice i:nth-child(${k+1})`,{opacity:.88,rotateX:-94,y:-34}, tn-0.26+0.022*k);
  tl.to (`#slice i:nth-child(${k+1})`,{rotateX:0,y:0,opacity:0,duration:.26,ease:"power2.out"}, tn-0.26+0.022*k);
}
```

切带层（六条 322px 高的斜向渐变，`top: 320*k`）：

```css
#slice{position:absolute;inset:0;z-index:8;pointer-events:none;perspective:1100px}
#slice i{position:absolute;left:0;width:1080px;height:322px;opacity:0;transform-origin:50% 0%;
  background:linear-gradient(90deg,rgba(255,46,147,0),rgba(255,46,147,.88) 32%,rgba(139,43,255,.9) 62%,rgba(0,229,255,0))}
```

要点：
- **`transformPerspective` 不要复位成 0**，写 `perspective(0px)` 会让该屏后续渲染异常；只复位 `transformOrigin`。
- Y 轴变体把切带改成竖条：宽 180px、`rotateY:94`、`x:34`。
- 新屏的视频 `data-start` 要比屏起点**早 0.5 s**（`max(0, t-0.55)`，`data-duration = d+0.55`），否则翻片到位那一刻还在黑帧。
- 翻片期间旧屏 `scale:.90 + opacity:0` 先退后场，不要只淡出（只淡出会露出黑底）。

### 立体旋转画中画（按需，不是每屏都要）

用户说"画中画要大、但不要每个转场都加"时，用 `rotateY` 翻入，尺寸 420–500px 宽，落在文字块的空边区。

```html
<div class="pip3d" id="p3-s06" style="left:686px;top:1180px;width:470px;height:264px">
  <video src="..." data-start="9.6" data-duration="5.5" muted playsinline preload="auto"></video>
</div>
```

```css
.pip3d{position:absolute;z-index:2;border-radius:14px;overflow:hidden;border:3px solid rgba(255,255,255,.62);
  box-shadow:0 30px 74px rgba(0,0,0,.62);background:#120614}
.pip3d::after{content:"";position:absolute;inset:0;pointer-events:none;
  background:linear-gradient(158deg,rgba(255,255,255,.24),rgba(255,255,255,0) 46%)}
```

```js
const side = px < 540 ? -1 : 1;                     // 贴哪边就从哪边翻进来
tl.set(SEL,{opacity:0,rotateY:-86*side,x:200*side,transformPerspective:1400,
            transformOrigin:(side<0?"left":"right")+" center"}, t+0.32);
tl.to (SEL,{opacity:1,rotateY:0,x:0,duration:.50,ease:"power3.out"}, t+0.32);
if (dur > 2.3) tl.to(SEL,{rotateY:9*side,duration:.55,ease:"sine.inOut",yoyo:true,repeat:1}, t+1.02);
```

纪律：
- 画中画的 `data-duration` 要覆盖整屏（`d+0.4`），否则片尾留一个空边框。
- 位置必须避开文字块（band 屏文字在 206–500，hero 屏 760–1100，card 屏 470–1430）。
- 画中画内容与主屏必须不同源；同源会被当成"叠错了"。


### 画中画换位对转（多卡不固定）

一屏放 2 张卡，屏中段换位并各转一圈，观众会觉得"卡片是活的"。单卡则走"漂移 + 三段尺度切换"。

```js
// 入场：逐张 3D 翻入（0.11s 错峰）
tl.set('#p3-s06-0',{opacity:0,rotateY:-86,x:-220,transformPerspective:1400,transformOrigin:"left center"}, te);
tl.to ('#p3-s06-0',{opacity:1,rotateY:0,x:0,duration:.52,ease:"power3.out"}, te);
// 漂移：整数次往返，结束正好回 y:0（不要用 repeat:-1，换位时会打架）
tl.to('#p3-s06-0',{y:28,duration:.45,ease:"sine.inOut",yoyo:true,repeat:1}, t0);
// 换位对转：一张缩小让路、一张放大抢戏，各转 180 后再补到 360 回正
tl.set('#p3-s06-1',{zIndex:3}, tS-.03);
tl.to ('#p3-s06-0',{x:534,y:250,rotate:180,scale:.92,duration:.68,ease:"power3.inOut"}, tS);
tl.to ('#p3-s06-1',{x:-534,y:-250,rotate:-180,scale:1.10,duration:.68,ease:"power3.inOut"}, tS);
tl.to ('#p3-s06-0',{rotate:360,duration:.42,ease:"power3.out"}, tS+.68);
tl.to ('#p3-s06-1',{rotate:-360,duration:.42,ease:"power3.out"}, tS+.68);
```

单卡版本：

```js
tl.to(SEL,{scale:1.20,duration:.52,ease:"sine.inOut"}, tIn+.04);   // 放大抢戏
tl.to(SEL,{scale:.90,duration:.54,ease:"sine.inOut"}, tIn+.58);    // 缩小退让
tl.to(SEL,{scale:1.0,duration:.42,ease:"back.out(1.9)"}, tIn+1.14); // 回正
tl.to(SEL,{x:-58,duration:.72,ease:"sine.inOut",yoyo:true,repeat:1}, tIn+.24);
```

纪律：
- 换位必须在漂移结束之后（留 0.14s 静止），否则 y 属性被两个 tween 抢，lint 报 `overlapping_gsap_tweens`，画面会抖。
- 换位时 `scale` 别超过 1.25，否则竖屏里像"整屏碎片"，会盖住主体人物。
- 卡片落点避开 HUD（y<130）和字幕行（y≈1560），两侧留边 ≥30px。

### 素材剧情关联（"偷师"类片子的硬要求）

讲开源项目时，画面必须是"该项目真实在做的事"，不能随便配一段抽象实拍：

| 口播 | 画面 |
| --- | --- |
| LosslessCut 无损切 | 时间轴上一条切割线 + 时间码（`04:20:00 - 01:14:00`） |
| auto-editor 一条命令 | 鼠标在调色/时间轴界面上操作 |
| Shotcut / Blender 免费多轨 | 剪辑师坐在多屏前 |
| "招式全偷过来了" | 剪辑室全景 |

素材页脚注写明出处与星数（`MIT 开源 · 无损剪切`、`GitHub stars 46.9k`），口播里的数字才能核。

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
| 3D 翻片到位后整屏错位/发黑 | `transformPerspective:0` 复位 | 只复位 `transformOrigin`，perspective 留着 |
| 翻片到位那一刻是黑帧 | 视频 `data-start` = 屏起点 | 提前 0.5 s：`max(0,t-0.55)`、`data-duration=d+0.55` |
| 画中画片尾留空框 | `data-duration` 短于屏时长 | `d+0.4` |
| 转场处 0.17s 全黑（blackdetect 命中） | 遮挡块背景用了 `#07030A` 这类近纯黑 | 遮挡块改彩色渐变（洋红→紫→青），黑块盖屏就是黑场 |
| 暗素材交接出黑窗 | 两屏都用了暗调素材（夜景/剪影） | 换转场机制（上层滑走/延长遮挡），或单独提亮该屏 `brightness(1.3~1.45)` |
| 改错屏的转场 | `trans(idx)` 的 `idx` 是**目标屏索引**，`tn = cues[idx].t` | 进入 s09 用 `i==8`，不是 `i==9` |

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
