# 纯动效卡点片：满屏原片、字级弹入、镜头转场

> 爆炸 / 突发层（EX01–EX08）见 [explosion-fx.md](explosion-fx.md)；本文件管满屏素材、窗口和字级弹入，不重复记爆炸层。

**这条是做「不要配音、不要字幕轨，只要文字动效 + BGM 卡点」的竖屏片时用的。** 声音走 [bgm.md](bgm.md) 的单轨版（无 sidechain），画面按本文。

一句话原则：**画面别压暗，字要炸出来，动效全卡在鼓点上。**

## 1. 素材满屏，不要压暗

反面教材（很容易踩）：为了让白字看得清，把底片 `opacity` 降到 0.3，再加一层全屏渐变 scrim、上下一对 fade、一层 cool-grade、一层 `cue-dim`。五层叠起来的结果是原片只剩一团灰，用户第一句反馈永远是「画面太黑了」。

正确做法：

- 底片 `opacity: 1`，`object-fit: cover`，`width/height: 100%`，**不加任何 scrim**。
- 白字可读性用**局部手段**解决，不用全屏压暗：
  - `-webkit-text-stroke: 1.4px rgba(2,6,14,.55)`（细描边，亮背景上救字最便宜）
  - 5 层 `text-shadow`（0 2px, 0 6px, 0 14px, 0 0 22px, 0 0 44px 的深色），把字和背景「隔」开
  - 真正需要局部对比时，只在文字行的气泡层做半透明底（`rgba(0,0,0,.35)` + 圆角），**只占文字那块面积**
- 素材挑**天然偏暗**的底片（夜景、深色机房、暗调产品特写）。挑对了就不用压暗。
- 素材本身亮到没救时，换镜头，不要压暗。

## 2. 字级弹入：一个字符一个 span

整行 `fromTo` 弹入很廉价。要做成字符级：

```python
# 每个字符一个 span，关键词单独包一层，二者叠加不换行
def mark(text):
    out, buf = [], ""
    for ch in text:
        if ch == "\n":
            out.append('<br>'); continue
        cls = "ch kw" if in_keyword(...) else "ch"
        out.append(f'<span class="{cls}">{ch}</span>')
```

```js
// 每字符 0.055s 间隔，最后 0.10s 收尾；ease 用 back.out 才有"弹"
tl.from(".s7 .ch", { y: 26, opacity: 0, scale: .92, rotateX: -40,
                     duration: .34, ease: "back.out(2.2)", stagger: .055 }, 0);
```

- `stagger` 0.04–0.06s：更快像卡顿，更慢像打字机。
- 关键词（`kw`）额外给 `color` + `text-shadow` 光晕 + 略大的 `scale` 收尾，**不要给关键词单独换字体**。
- 粗体字库配 `font-weight: 900` 的黑体；细辅助行 500。别混系统字重。

## 3. 字号自动收缩（一屏一句，句长不定）

一屏文案长度从 4 字到 20 字都有，固定 `font-size` 一定会溢出。按最长行算：

```python
def fit(lines, base=118, min_fs=64, max_chars=9):
    longest = max(len(l) for l in lines)
    fs = base if longest <= max_chars else max(min_fs, int(base * max_chars / longest))
    return fs, round(fs * 0.13)  # 字号 + 行距
```

- 一屏最多 3 行；超过就拆屏，不要缩到 60 以下（手机上看不清）。
- 需要更大冲击时，把一句拆成两屏（例如 `恭迎` / `Astra 6.3。`），后一屏字放到 150+。

## 4. 关键词着色：全片只用三色

给每屏一个 `accent`，只染 `kw`：

| accent | 色值 | 用在 |
| --- | --- | --- |
| ember | `#FF5A3C` | 否定、冲突、被打脸 |
| cyan | `#3CE0FF` | 事实、能力、成品 |
| gold | `#FFC53D` | 忠诚、终局、恭迎 |

三色之外不许再加色。HUD 与进度条也用这三色，全片才像一个系统。

## 5. 镜头转场 / 大图窗口 / 抓取感

不要只靠切换底片换镜头，加这三类：

**a. 弹出大图窗口**：1000×560 的圆角窗口，四角 HUD 括号 + 一条扫描线，进出场用
`scale .82 → 1` + `back.out(1.7)`，出场 `scale 1 → .9` + `power2.in`。
窗口里放横版素材（16:9 裁切），底片继续满屏 —— 层次感立刻出来。

**b. 缩放回原位**：弹到 `scale 1.0` 后再缓推 `1 → 1.03`（`ease: "none"`，覆盖整个停留段），不要弹完就死住。

**c. 抓取感（手把素材抓紧）**：三段叠起来就够，不需要真做 3D：
- 素材进：`scale .7, rotate -6°, opacity 0` → `scale 1, rotate 0`
- 同时给一个 `filter: blur(8px) → 0`
- 关键帧上加 2 帧 `scale 1.06` 的「过冲」，再回 1 —— 视觉上就是"抓住甩进来"

**d. 卡点 boom**：在 BGM 的 drop 帧，双行金字 + `flash` + `ring` + 整屏 `shake`（±6px，0.18s，`power4.out`），一行 200 号字。

## 6. 每个弹出必须踩在拍点上

先定 BPM 和相位，再排时间码，不要先排画面再找音乐。

```python
beat = 60 / bpm              # 126 BPM → 0.476s
t_n  = phase + n * beat      # phase 从音乐实测的 downbeat 拿
```

- 每屏起点 = 最近的 beat（或 2 拍）。
- 弹入动效 0.34s，必须**在下一拍之前完成**，否则视觉和音乐打架。
- drop 帧单独算：用 `ffmpeg -af astats` 或听感标注，卡死在 drop 上，其他屏围着它排。
- 交付前对一遍 `cues.json` 的时间码与波形峰值，误差 ≤ 0.03s。

## 7. 素材去重：一条片子不许用两遍

「不要重复放同一个视频」是硬要求。做法是**切片**，每屏一段独立文件：

```sh
ffmpeg -ss $off -i src.mp4 -t $dur -an -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920" \
       -c:v libx264 -crf 19 -pix_fmt yuv420p bg01.mp4
```

- 源素材时长不够切？降 `data-playback-rate`（0.75/0.5）或换素材，不要复用同一段。
- 上传片（用户自己给的）可以拆成 2–3 段分散用，但不能整段循环。
- 上线前跑 `scripts/check_material_reuse.py out/compositions/film.html`：同一 `src` 出现 >1 次就报错。

## 8. 三个引擎级坑（不踩不知道，踩了很难查）

**a. `fromTo` 的 from 值在 paused timeline 创建时就渲染**
扫描线的 `fromTo({opacity:.92} → {opacity:0})`，会让白线从 0 秒就常驻全片。改成：

```js
tl.set(".scan", { opacity: 0 }, 0);        // 先设隐藏
tl.to(".scan", { opacity: .9, duration: .2 }, t);   // 再显
tl.to(".scan", { opacity: 0, duration: .3 }, t + .5);
```

**b. `radial-gradient` 元素一多，采集层前半段发黑**
给 29 屏各加一个径向光晕（≥28 个同类元素），快照前半段直接变纯黑 —— lint 报 `composition_heavy_overlay_count_high`。光晕改用线性渐变，或干脆删掉，靠 `text-shadow` 做发光。

**c. 负 `z-index` 会消失**
`.line { z-index: -1 }` 在没有 stacking context 的父级里直接渲染不出来。全部改**正向层叠**：文字层 `z-index: 1`，气泡/窗口 2，HUD 3。

## 9. 交付口径（无配音版）

- 音频策略仍然 `audio: "required"`（有 BGM 就必须 required，默认 optional 证明不了声音存在）。
- 验收项替换：不做「每段旁白都在 / 段间不重叠 / BGM 有闪避」，改做 **「BGM 全程有信号、无断点」「弹入峰值对齐拍点」「boom 与 drop 对齐」**。
- 文件名里不要写「字幕版」——没有字幕轨就不要这么叫，用户会去找字幕。

## 自检顺序

1. `lint-project.mjs`：0 error。`heavy_overlay` / `negative_z_index` 是真实故障前兆，不能当警告放过。
2. `hyperframes snapshot --at` 抽 8–12 帧，看 contact sheet：**首帧不是黑、每屏字不溢出、亮背景上字能读、boom 是双行大字**。
3. `check_material_reuse.py`：素材无复用。
4. 导出后 `ffmpeg -vf blackdetect=d=0.5:pix_th=0.10`：命中要看中帧，深色底正常误判不算缺陷。
