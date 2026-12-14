# 突发爆炸动效：把「爆炸」当标点，不当背景

**突发爆炸是标点，不是滤镜。** 它只负责三件事：第一屏抓住人、版本号 / 数字砸中观众、反转点给一拳。没有信息落点的爆炸，就是花屏。

适用范围：发布快讯、版本揭晓、数字落点、结论反转。A / B / C 模式都能用，但预算和音效策略不同。

## 1. 三条硬纪律

1. **有落点才炸。** 每次爆炸必须指向一个版本号、一个数字或一句结论；`cues.json` 里写不出 `info` 就不许排。
2. **一集 ≤5 次、单次 ≤0.6 s。** 突发条每集 ≤1 次、只在开场前 3 秒。白闪 ≤5 次、单次 ≤0.12 s、间隔 ≥0.5 s，禁止每秒 ≥3 次全屏亮度剧变。
3. **炸完必须收。** 星芒、冲击波、碎片、速度线用 `tl.set` 复位；震屏层单独包一层；出现过的 `filter` 一律清掉。否则 0.7 秒后镜头还在抖、亮点还挂在下一屏上（同 R14 / R26）。

## 2. 层与角色

| 层 | z-index | 放什么 | 备注 |
| --- | --- | --- | --- |
| 当前屏 | 3 | 底片 / 背景 | 不加全屏压暗 |
| 爆炸背层 | 当前屏内 1–2 | 星芒、冲击波、碎片、数字后方的光 | 必须在文字下方 |
| 文字 | 4 | 主体文字 | 爆炸不能挡住字的主流 |
| HUD / 突发条 | 6 | 突发、来源、角标 | 突发条只在前 3 秒出现 |
| 爆炸前层 | 7 | 白闪、速度线 | 只放瞬时元素，常驻必出残影 |
| 转场 | 8–9 | X01/X02/X03、逐屏转场 | 遵守 [transition-recipes.md](transition-recipes.md) |

**不要负 z-index。** 爆炸背层放在当前屏里，靠 DOM 顺序和当前屏的层叠上下文压在文字下方；前层白闪放在宿主层 z-index 7，低于转场 8–9。

## 3. 八个可复用配方

下文 `t` 是爆炸起点（秒，场景相对时间）；`tl` 是这条屏的 paused GSAP timeline。

### EX01 突发条拍入

```html
<div class="breaking"><i></i>突发</div>
```

```css
.breaking {
  position: absolute; left: 72px; top: 150px; z-index: 6;
  display: flex; align-items: center; gap: 12px;
  padding: 14px 28px 14px 22px; font-size: 44px; font-weight: 900;
  letter-spacing: .12em; color: #05070f; background: #FF5A3C;
  clip-path: polygon(0 0, 100% 0, 92% 100%, 0 100%);
  transform-origin: left center;
}
.breaking i { width: 16px; height: 16px; border-radius: 50%; background: #05070f; }
```

```js
tl.from(".breaking", { scale: 1.45, rotate: -3, opacity: 0,
  duration: .26, ease: "back.out(2.4)" }, t)
  .to(".breaking i", { opacity: .25, duration: .18, yoyo: true, repeat: 5,
    ease: "none" }, t + .1)
  .set(".breaking i", { opacity: 1 }, t + 1.3);
```

规则：一条片子最多一次，只放开场；不要每屏都贴「突发」。`i` 的闪烁必须 `set` 收回。

### EX02 全屏白闪

```css
#fxFront { position: absolute; inset: 0; z-index: 7; pointer-events: none; background: #fff; opacity: 0; }
```

```js
tl.set("#fxFront", { opacity: .82 }, t - .02)
  .to("#fxFront", { opacity: 0, duration: .12, ease: "power2.out" }, t)
  .set("#fxFront", { opacity: 0 }, t + .14);
```

规则：只给 boom / 版本揭晓 / 结论落点；单次 ≤0.12 s；两次间隔 ≥0.5 s；一集 ≤5 次。这是「突发」的标点，不是氛围灯。

### EX03 冲击波

```css
.fxBack { position: absolute; inset: 0; z-index: 1; pointer-events: none; overflow: hidden; }
.shockwave {
  position: absolute; left: 240px; top: 660px; width: 600px; height: 600px;
  border: 6px solid #FFC53D; border-radius: 50%; opacity: 0;
  transform-origin: 50% 50%;
}
```

```js
tl.set(".shockwave", { scale: .12, opacity: 0 }, 0)
  .set(".shockwave", { opacity: 1 }, t)
  .to(".shockwave", { scale: 3.4, opacity: 0, duration: .48,
    ease: "expo.out", stagger: .06 }, t)
  .set(".shockwave", { scale: .12, opacity: 0 }, t + .62);
```

两圈就够（第二个 `.shockwave` 用更细的边、更晚一点）；不要每个数字都放。

### EX04 碎片爆散

```html
<div class="debris"><i></i><i></i><i></i><i></i><i></i><i></i>
  <i></i><i></i><i></i><i></i><i></i><i></i></div>
```

```css
.debris { position: absolute; inset: 0; }
.debris i {
  position: absolute; left: 520px; top: 900px; width: 38px; height: 16px;
  opacity: 0; background: #FFC53D;
  clip-path: polygon(0 0, 100% 20%, 80% 100%, 10% 80%);
}
.debris i:nth-child(3n) { background: #FF5A3C; }
.debris i:nth-child(3n+1) { background: #3CE0FF; }
```

```js
const d = gsap.utils.random;
tl.set(".debris i", { x: 0, y: 0, rotate: 0, scale: .35, opacity: 0 }, 0)
  .set(".debris i", { opacity: 1 }, t)
  .to(".debris i", {
    x: () => d(-380, 380), y: () => d(-480, 480),
    rotate: () => d(-540, 540), scale: () => d(.6, 1.4),
    duration: .52, ease: "power2.out",
    stagger: { each: .008, from: "center" }
  }, t)
  .to(".debris i", { opacity: 0, duration: .14 }, t + .42)
  .set(".debris i", { opacity: 0 }, t + .6);
```

规则：最多 18 片；导出需要逐帧可复现时把随机值换成固定数组，不要用未固定种子的 `Math.random()`。碎片不要铺满屏，否则像马赛克。

### EX05 爆炸星芒 / 爆炸贴纸

```css
.star {
  position: absolute; left: 260px; top: 470px; width: 560px; height: 560px;
  opacity: 0; background: linear-gradient(155deg, #FFC53D 0%, #FF5A3C 72%);
  clip-path: polygon(50% 0%, 61% 27%, 85% 15%, 77% 39%, 100% 50%,
    77% 61%, 85% 85%, 61% 73%, 50% 100%, 39% 73%, 15% 85%, 23% 61%,
    0% 50%, 23% 39%, 15% 15%, 39% 27%);
  transform-origin: 50% 50%;
}
```

```js
tl.set(".star", { scale: 0, rotate: -18, opacity: 0 }, 0)
  .to(".star", { scale: 1, rotate: 0, opacity: 1, duration: .46,
    ease: "back.out(2.2)" }, t)
  .to(".star", { rotate: 6, scale: 1.05, duration: .18, yoyo: true,
    repeat: 1, ease: "sine.inOut" }, t + .5)
  .to(".star", { scale: 1.35, opacity: 0, duration: .2, ease: "power2.in" }, t + .85)
  .set(".star", { scale: 0, opacity: 0 }, t + 1.1);
```

星芒只当爆炸背层，字必须压在它上面，并且加好深色字影。星芒颜色只从三色里取：ember / gold / cyan。

### EX06 屏幕震击

```css
.shakeRoot { position: absolute; inset: 0; }
```

```js
tl.to(".shakeRoot", { x: 9, y: -7, duration: .05, ease: "none" }, t)
  .to(".shakeRoot", { x: -8, y: 6, duration: .05, ease: "none" }, t + .05)
  .to(".shakeRoot", { x: 5, y: -4, duration: .05, ease: "none" }, t + .10)
  .to(".shakeRoot", { x: -3, y: 2, duration: .05, ease: "none" }, t + .15)
  .set(".shakeRoot", { x: 0, y: 0 }, t + .22);
```

规则：震幅 ≤10px，时长 ≤0.3 s；不要震 3 秒。**震屏层必须与 1→1.03 缓推分开**：缓推放在 `#stage`，震屏放在 `.shakeRoot`，否则两个 transform 补间互相抢，抽帧会看到文字跳位。

### EX07 数字砸落

```css
.bigNum {
  position: relative; z-index: 4; font-size: 220px; font-weight: 900;
  font-variant-numeric: tabular-nums; line-height: 1;
}
```

```js
tl.set(".bigNum", { scale: 1.45, opacity: 0, filter: "blur(12px)" }, 0)
  .to(".bigNum", { scale: 1, opacity: 1, filter: "blur(0px)",
    duration: .34, ease: "expo.out" }, t)
  .to(".bigNum", { scale: 1.05, duration: .1, yoyo: true, repeat: 1,
    ease: "power1.inOut" }, t + .36)
  .set(".bigNum", { filter: "none" }, t + .62);
```

数字的落点必须和 BGM 的鼓点重合；数字后面如果还有一句话，把那句话放到数字落定之后 0.15–0.25 s，别和数字同时抢。

### EX08 放射速度线

```html
<div class="speed">
  <i style="--a: 0deg"><b></b></i><i style="--a: 30deg"><b></b></i>
  <i style="--a: 60deg"><b></b></i><i style="--a: 90deg"><b></b></i>
  <i style="--a: 120deg"><b></b></i><i style="--a: 150deg"><b></b></i>
  <i style="--a: 180deg"><b></b></i><i style="--a: 210deg"><b></b></i>
  <i style="--a: 240deg"><b></b></i><i style="--a: 270deg"><b></b></i>
  <i style="--a: 300deg"><b></b></i><i style="--a: 330deg"><b></b></i>
</div>
```

```css
.speed { position: absolute; inset: 0; z-index: 7; pointer-events: none; opacity: 0; }
.speed i {
  position: absolute; left: 540px; top: 960px; width: 240px; height: 4px;
  transform: rotate(var(--a)); transform-origin: 0 50%;
  background: linear-gradient(90deg, rgba(255,255,255,.9), rgba(255,255,255,0));
}
.speed i b { display: block; width: 100%; height: 100%; transform-origin: 0 50%; }
```

```js
tl.set(".speed", { opacity: 0 }, 0)
  .set(".speed", { opacity: 1 }, t)
  .fromTo(".speed i b", { scaleX: .1, opacity: .9 },
    { scaleX: 1.6, opacity: 0, duration: .28, ease: "power2.out",
      stagger: .012 }, t)
  .set(".speed", { opacity: 0 }, t + .32);
```

速度线只做前层，0.3 秒内消失；不要用 `radial-gradient` 铺一圈光晕，光晕会触发 `composition_heavy_overlay_count_high`（全片 `radial-gradient` ≤20 个），也会把背景压灰。

## 4. 声音：爆炸要有音，但别盖住人声

- 三件套：`boom`（低频冲击）+ `riser`（0.3–0.5 s 上升）+ `tail`（0.2–0.3 s 尾音）。能合成就不下载版权不明的素材。
- A 模式：boom 峰值 −18 ~ −15 dBFS，压在旁白之下；BGM 在爆炸点额外让 3–5 dB，0.25 s 内恢复。
- B / C 模式：boom 可到 −12 dBFS，由 limiter 兜真峰值；全片爆炸音效 ≤5 次。
- 爆炸和旁白同时出现时，旁白先落地，boom 后 40–60 ms 起来；不要把「砰」盖在数字上。
- 无配音版里 BGM 卡 drop；boom 与 drop 同帧开始，检测误差 ≤0.03 s。

## 5. 一个最小爆炸编排

以「版本揭晓 + 版本号砸落」为例，`t` 为 drop 帧：

```js
// 1) 转场先收干净（见 transition-recipes.md），字效在切点 +0.12 s
// 2) 爆炸背层：星芒 + 冲击波
tl.to(".star", { scale: 1, rotate: 0, opacity: 1, duration: .46,
  ease: "back.out(2.2)" }, t)
  .set(".shockwave", { opacity: 1 }, t)
  .to(".shockwave", { scale: 3.4, opacity: 0, duration: .48,
    ease: "expo.out" }, t)
  // 3) 前层：白闪 + 震屏
  .set("#fxFront", { opacity: .82 }, t - .02)
  .to("#fxFront", { opacity: 0, duration: .12 }, t)
  .to(".shakeRoot", { x: 9, y: -7, duration: .05, ease: "none" }, t)
  .to(".shakeRoot", { x: -8, y: 6, duration: .05, ease: "none" }, t + .05)
  .set(".shakeRoot", { x: 0, y: 0 }, t + .22)
  // 4) 版本号在下一拍前落定
  .to(".bigNum", { scale: 1, opacity: 1, filter: "blur(0px)",
    duration: .34, ease: "expo.out" }, t)
  .set(".bigNum", { filter: "none" }, t + .62);
```

## 6. 爆炸预算校验

把排好的图片时间轴写成 `cues.json`，跑确定性 Guard：

```json
{
  "fps": 30,
  "beat_sec": 0.5,
  "lock_to_beat": true,
  "screens": [
    {"id": "S1", "t": 0.0, "dur": 2.0, "transition": "open"},
    {"id": "S2", "t": 2.0, "dur": 1.5, "transition": "M2"}
  ],
  "breaking": [{"t": 0.0, "label": "突发"}],
  "explosions": [
    {"t": 0.0, "dur": 0.5, "screen": "S1", "info": "英伟达不是唯一",
     "fx": ["EX01", "EX03", "EX06"]},
    {"t": 2.0, "dur": 0.55, "screen": "S2", "info": "1214 揭晓",
     "fx": ["EX02", "EX04", "EX05"]}
  ],
  "flashes": [{"t": 2.0, "dur": 0.12}]
}
```

```sh
python3 scripts/check_fx_budget.py examples/deepseek-1214/cues.json
```

检查项：

- `explosions` 次数 ≤5，单次 `dur` ≤0.6 s，`info` 非空，`fx` 全部在 EX01–EX08 白名单内；
- `flashes` 次数 ≤5，单次 ≤0.12 s，相邻起点 ≥0.5 s；
- `breaking` ≤1 次，且只落在前 3 秒；
- 给了 `screens` 时，时间轴从 0 开始、连续无重叠；给了 `lock_to_beat` 时，屏起点和爆炸点都落在拍点上。

抽帧再确认两件事：爆炸后 0.7 秒画面里没有任何残余亮斑；爆炸那一屏文字仍可读，没有被碎片 / 星芒吃掉。

## 7. 常见翻车

| 现象 | 根因 | 修法 |
| --- | --- | --- |
| 全片像迪厅 | 每屏都炸、白闪连用 | 按预算删到 ≤5 次；白闪只留版本 / 数字落点 |
| 炸完下一屏还有亮点 | 星芒 / 碎片只 `to(opacity:0)` 没 `set` 复位 | 末尾 `tl.set(..., {opacity:0, scale:0})` |
| 字在抖、背景不抖，或反过来 | 震屏挂错层 | 单独 `.shakeRoot`，别和缓推抢 transform |
| 爆炸把文字盖住 | 星芒 / 碎片在当前屏 upper layer | 爆炸背层放当前屏内、文字下；前层只留白闪 / 速度线 |
| 白闪后画面发灰 | 白闪层没复位，或用了全屏 scrim | `set` 复位；文字可读性用描边 + text-shadow，不压暗 |
| 大量光晕导致前半段发黑 | 径向渐变 ≥28 个 | 光晕改线性渐变 / text-shadow；保留数量 ≤20 |
| 爆炸像模板 | 五个数字每个都同一套 EX | 同一套配方组合一集最多用 2 次；数字落点轮换 EX03 / EX07，别每次都叠满 EX02 + EX04 + EX05 |
| 导出两次碎片位置不同 | 未固定随机数 | 用固定数组或带种子随机；影响 A/B 对比的镜头尤其要固定 |
| 被平台限流 | 用「突发」造谣 / 夸大 / 未授权素材 | 「突发」只给真实更新；素材来源标注；不写官方没说的数字 |
