---
name: kuaijiang-motion-line
description: 竖屏动效讲解片生产线——把一条科技/产品发布信息做成 60–80 秒 9:16 纯动效片，两种模式：①有人讲（官方素材截图 + 原生 HTML/CSS/GSAP 数据图形 + 逐段女声旁白 + 带闪避的 BGM）；②纯动效卡点（满屏原片不压暗 + 字级弹入 + 大图窗口/转场 + 激昂 BGM 卡拍，无配音无字幕）。文案按视频号推荐机制（收藏>转发>评论）收口，导出后按技术/画面/声音三项验收。当用户要做「竖屏讲解片」「爆款口播片」「发布会解读短视频」「动效图解视频」「9:16 旁白配 BGM 短片」「卡点弹出动效片」「视频号短视频文案」，或要复刻 HappyWan / Astra 恭迎体那类片子的做法时使用。
---

# 快讲 · 竖屏动效讲解片生产线

把一条发布信息压成 68 秒左右、能看完、能记住的竖屏片：钩子在 3 秒内出现，中段用「三刀」把事实砍进观众脑子，结尾给一句能被转发的金句。

## 什么时候走这条线

两种模式，开工先定一个：

| 模式 | 特征 | 走哪些步 |
| --- | --- | --- |
| **A. 有声讲解片** | 女声旁白 + BGM 闪避，画面图解事实 | 1–7 全走 |
| **B. 纯动效卡点片** | 无配音、无字幕轨，满屏原片 + 字级弹入 + 激昂 BGM 卡拍 | 1、2、3、5（单轨版）、6、7；画面按 [references/motion-effects.md](references/motion-effects.md) |

用户说「不要口播，只要动效」「文字弹出要卡点」「配 BGM 就行」→ 直接进 B。B 模式不要再问音色，问的是 BPM、drop 位置、素材能不能切片。

用户要一条**有人讲、但有画面**的竖屏短视频，且素材本身是「一个新产品/一次发布/一组参数」→ 走 A。纯口播真人出镜不走这条线。

## 开工前必须问清的四件事

一次性问完，不要边做边问：

1. **比例与时长**：默认 9:16 / 60–75 秒。用户有硬指标（朋友圈 30 秒、抖音 60 秒）按其来。
2. **声音**：只要旁白 / 旁白 + BGM / 全静音。用户没说 BGM 就先不生成，生成后要单独说明来源与版权状态。
3. **素材权限**：必须官方原图/原片优先。拿不到官方原图时，先说明只能做「原生图形 + 文字事实」，不要用媒体转述截图冒充官方。
4. **事实口径**：把要讲的数字列成清单，逐条给来源 URL。数字是这条片子唯一的信用来源。

## 七步生产线

### 1. 文案：先写钩子，再排三刀

按 [references/script-structure.md](references/script-structure.md)，并按 [references/wechat-channels.md](references/wechat-channels.md) 的平台机制收口。硬规则：

- 第一句必须是钩子，且点名对手或痛点（「好家伙，X 的对手来了」这种句式可用但不限于此）。**不许客套开场**。
- 中间用三个可量化的「刀口」推进，每个刀口配一个图形（对比条 / 计数格 / 价格尺）。
- 不要科普腔。每条不超过两行字，一屏一个信息。
- 结尾一句金句 + 一个开放提问，最后一行小字放数据来源。
- **平台加挂两件物**：中段一张能整屏截图的可收藏卡片（清单/判据/对照表），结尾一句具名转发理由（`转给那个总在纠结 X 的人`）。收藏与转发是视频号现权重的前两名，少一件这条片子就吃亏。
- **写完跑闸门**：`python3 scripts/lint_copy.py 文案表.md`，红线 0 才能进画面。词表在 `assets/copy-rules.json`，可改。

产出：逐场景文案表（场景号 / 屏幕文字 / 旁白文案 / 需要的图形）。

### 2. 素材：官方原件优先

- 官网 banner、官方图标、官方样片视频、官方发布片片段，抓到就存本地独立目录。
- 官方素材拿不到时，用 ffmpeg 从官方视频里裁片段和定格帧，进片时打「官方样片 / 官方发布片画面」角标。
- 每条被引用的数字都要有 URL，落在片尾脚注里。

### 3. 工程：一个 9:16 宿主 + N 个场景宿主

用 OpenMotion（或任意 hyperframes 兼容工程）建工程，骨架见 [assets/index-skeleton.html](assets/index-skeleton.html) 与 [assets/scene-skeleton.html](assets/scene-skeleton.html)。写代码前读 [references/scene-authoring.md](references/scene-authoring.md)，那里有 clip 计时契约和四个必踩的坑。

时间轴一律「场景起点 = 对应旁白起点」，场景时长按旁白实际长度给，不要先定时长再塞旁白。B 模式没有旁白，时间轴改为「场景起点 = 卡点」，先定 BPM 与 drop 帧再排屏，见 [references/motion-effects.md](references/motion-effects.md)。

**B 模式（纯动效卡点）的六件事**，做不对用户第一句就是「太黑 / 字太土」：

1. **满屏不压暗**：底片 opacity 1、无 scrim；可读性靠描边 + 多层 text-shadow 解决，不用全屏滤色。
2. **字级弹入**：每字一个 `span.ch`，`stagger .055s`，`ease: back.out`；关键词叠 `span.kw` 单独着色。
3. **字号自动收缩**：按最长行算，一屏 ≤3 行，最小不低于 64px。用 `scripts/split_text.py --fit`。
4. **三色封顶**：每屏一个 accent（ember/cyan/gold），只染关键词。
5. **镜头要有层次**：大图窗口（圆角 + 四角 HUD + 扫描线）、缩放回原位、抓取式入画、drop 帧 boom 双行大字。
6. **素材切片去重**：每屏一段独立 mp4（`ffmpeg -ss -t -an -crf 19`），上线前跑 `scripts/check_material_reuse.py`。

### 4. 配音：一条音色，七段情绪

按 [references/voiceover.md](references/voiceover.md)。要点：

- 逐场景单独生成（不是为了拆调用，是为了让每段落在自己的画面上、便于单独调情绪）。
- 第一条生成后，把其中一段当作音色锚，后面所有段用参考音频模式（`@音频1`）生成，保证是同一个人、同一个语速基线。
- 「抑扬顿挫」要做，但**不要为了情绪牺牲语速一致性**：后段压低声线、放慢语速是这条线最容易翻车的地方，观众会觉得换了个人。
- 全部归一化到 −16 LUFS，变速只在 1.00–1.08 之间，超过就改时间轴。

### 5. 混音：BGM 必须自己会躲

按 [references/bgm.md](references/bgm.md)。BGM 不做闪避就是噪音。

- 生成或取得无 vocal 的器乐铺底，拉到片长。
- 挖中频（1.5–3 kHz 处 −3 dB）给人声让位，切掉 90 Hz 以下。
- 用旁白轨做 sidechain 闪避，说话时压 6–8 dB。
- 片头淡入 1.5 秒、片尾淡出 3–4 秒，末 2 秒安静收尾。

### 6. 导出与三项验收

按 [references/qa.md](references/qa.md)，并用 `scripts/check_delivery.sh` 跑一遍。三条硬门槛：

- **技术**：容器/编码/分辨率/帧率/时长/音频策略与快照一致，全片可解码，首/中/尾可寻址。
- **画面**：**没有黑场**。场景被拉长后，视频片段的 `data-duration` 常常短于宿主时长，尾巴就黑给你看——这是这条线最高频的缺陷。
- **声音**：整片 −16 LUFS 上下 0.5，真峰值 ≤ −1 dB，每段旁白都有声，段间不重叠，BGM 在说话时明显退后。

### 7. 交付

成片 + 一页验收记录（导出任务、哈希、技术报告、逐段文案与情绪、声音实测、播放校验、遗留限制）。

## 硬规则（每条都是踩过的）

1. **`data-duration` 必须 ≥ 宿主场景时长**，视频/音频片段都一样。少 0.2 秒就是一条黑边。
2. **同一元素多次 `fromTo` 必加 `immediateRender: false`**，否则第二段补间会在时间轴 0 点就生效。
3. **渐变色挂在动画层**，不要挂外层容器：父级 `background-clip: text` 会让内层 `opacity: 0` 的文字提前显形。
4. **补间选择器写完就核一次类名**（`.s3-b1` 写成 `.s3-bar1` 这种错不会报错，只会让柱状图一开场就是满格）。
5. **长定格超过 5 秒就补一条极缓推近**（1 → 1.03，`ease: "none"`），否则观众以为片子卡了。
6. **不要用渲染器自带的 render 子命令做交付**，用它导出或走工程自带导出链路；本地只做低分辨率抽帧自检。
7. **前 3 秒不许客套**：没有「大家好」「我是」「话不多说」，开口就是结论、冲突或代价；自我介绍只放片尾。
8. **AI 画面与数字人，前 5 秒必须标「AI 生成」**：这是平台硬规定，不是风格选择；片尾角标替代不了它，不标会限流下架。
9. **口播稿零导流**：不出现「加微信」「扫码」「私信我」「评论区扣 1」，联系方式只放主页；也不写「点赞过千更新」这类诱导。
10. **一条只讲一件事**：30–90 秒是甜区；超过 90 秒每 20–30 秒必须补一个可存物，否则长片只吃到前 3 秒留存那一档。
11. **不许全屏压暗素材**：`.bgv{opacity:.3}` + scrim + 上下 fade + 调色层叠五层，原片就废了。要么挑暗底素材，要么在文字气泡上做局部半透明底。
12. **一条片子不许把同一段视频用两遍**：用户会直接说「怎么又是这个」。切片，每屏一段；`scripts/check_material_reuse.py` 是闸门。
13. **`fromTo` 的 from 值在 paused 时间轴创建时就渲染**：扫描线/闪白这类"从可见到不可见"的补间，必须拆成 `tl.set(hidden)` + `tl.to(visible)` + `tl.to(hidden)`，否则它会从 0 秒常驻。
14. **`radial-gradient` 光晕不要超过 20 个**（29 屏各加一个就会中招）：采集层前半段直接发黑，lint 报 `composition_heavy_overlay_count_high`。改用线性渐变或靠 `text-shadow` 发光。
15. **负 `z-index` 会消失**：文字层一律正向 `z-index: 1/2/3` 叠，不要 `-1`。

## 目录

- [references/script-structure.md](references/script-structure.md) — 钩子/三刀/金句的写法与字形规范
- [references/wechat-channels.md](references/wechat-channels.md) — 视频号推荐机制→文案动作：权重排序、可存物位、转发理由、红线、交付前 12 问
- [references/scene-authoring.md](references/scene-authoring.md) — clip 计时契约、补间规范、安全区
- [references/motion-effects.md](references/motion-effects.md) — **B 模式**：满屏不压暗、字级弹入、自动字号、三色着色、大图窗口/抓取转场、卡点 boom、素材切片去重、三个引擎级坑
- [references/voiceover.md](references/voiceover.md) — 音色锚、情绪指令、响度归一与时长权衡
- [references/bgm.md](references/bgm.md) — BGM 生成与闪避参数
- [references/qa.md](references/qa.md) — 验收清单与常见故障对照表
- `assets/copy-rules.json` — 结构化文案规则（权重顺序、必挂元素、红线词表）
- `scripts/lint_copy.py` — 文案闸门：红线词/客套开头/可存物/转发理由/评论钩子/AI 标注
- `scripts/normalize_lufs.py` — 批量响度归一化
- `scripts/build_audio_bed.py` — BGM 闪避 + 母带试混
- `scripts/check_delivery.sh` — 黑场/响度/语音窗口体检
- `scripts/split_text.py` — 文案→字级 span（关键词叠 kw）+ 自动字号
- `scripts/check_material_reuse.py` — 素材复用闸门（同一 src 出现 >1 次报错）
- `assets/index-skeleton.html`、`assets/scene-skeleton.html` — 可直接改的骨架
