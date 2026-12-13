---
name: kuaijiang-motion-line
description: 竖屏动效片生产线——60–80 秒 9:16，三种模式：A 有声讲解片（女声旁白 + BGM 闪避）、B 纯动效卡点片（满屏原片不压暗 + 12 套字效轮换 + 激昂 BGM 卡拍）、C 纯文字动效片（无旁白、无字幕轨，字即画面）。文案按视频号推荐机制（收藏>转发>评论）收口，导出后按技术/画面/声音三项验收。用于「竖屏讲解片」「爆款口播片」「发布会解读短视频」「动效图解视频」「卡点弹出动效片」「纯文字动效视频」「视频号短视频文案」。
---

<!-- compiled: asc-ir 0.3 by hand | rule ids stable，引用时用 P/R/F/S 编号 -->

# 快讲 · 竖屏动效片生产线

<!-- CONTRACT: 本文是指令规范。用户要方案/文案/大纲时只产出对应交付物并引用规则编号，不要直接开工渲染。 -->

## GOAL

```asc
GOAL 用一条发布信息，做出 60–80 秒、钩子 3 秒内出现、结尾可被转发的 9:16 竖屏动效片
```

## SAFETY

```asc
MUST_NOT 全屏压暗素材（opacity<1 / 全屏 scrim / 上下 fade / 调色层） // S01
MUST_NOT 同一段视频或同一套字效连用两次 // S02
MUST_NOT 前 3 秒客套（大家好/我是/话不多说） // S03
MUST_NOT 口播稿导流（加微信/扫码/私信我/评论区扣1/点赞过千更新） // S04
MUST_NOT 编造数字、把媒体转述截图当官方原图 // S05
MUST_NOT AI 画面与数字人不标「AI 生成」（须在前 5 秒） // S06
MUST_NOT 模式 B/C 输出字幕轨或 .srt（纯动效片没有第二层文字） // S07
```

## POLICY

```asc
P01 MUST 先定模式 A|B|C，再做任何素材与文案 // WHEN 用户未指定
P02 MUST 一条只讲一件事，30–90 秒甜区；>90 秒每 20–30 秒补一个可存物
P03 MUST 每个数字给来源 URL，落片尾脚注
P04 MUST 第 1 句点名对手或痛点，可用「好家伙，X 的对手来了」句式
P05 MUST 中段一张可整屏截图的可存卡片（清单/判据/对照表）
P06 MUST 结尾一句具名转发理由（转给那个…的人）+ 一个开放提问
P07 MUST 文案写完先跑 lint_copy.py，红线 0 才进画面
P08 MUST 场景起点 = 旁白起点（A 模式）｜= 拍点（B/C 模式）；先定 BPM 与 drop 帧再排屏
P09 MUST 一屏字效只用一套主角，弹入在下一拍前结束（126 BPM → 0.476 s）
P10 MUST 一集至少 5 套字效，按 references/text-motion-library.md 轮换
P11 MUST 关键词着色三色封顶：ember #FF5A3C / cyan #3CE0FF / gold #FFC53D
P12 MUST 字号按最长行自动收缩，一屏 ≤3 行，最小 64px
P13 MUST 素材切片：每屏一段独立文件，ffmpeg -ss -t -an -crf 19
P14 MUST BGM 自己让位（A 模式 sidechain）｜B/C 模式 −14 LUFS 顶起来
P15 MAY 用官方原图/原片做窗口内容；B/C 模式优先暗底实拍做满屏底片
```

## RULES

```asc
RULE R01 定模式
    WHEN 用户说「不要口播/只要动效/文字弹出卡点」 THEN MODE = B
    WHEN 用户说「不配字幕/纯文字动效/字即画面」     THEN MODE = C
    WHEN 用户要「有人讲」                           THEN MODE = A
    ELSE MODE = A

RULE R02 素材去重
    WHEN 同一 src 在成片被引用 >1 次
    THEN 切片重排；源片不够长 → 降 data-playback-rate 或换素材
    VERIFY scripts/check_material_reuse.py → 必须 PASS

RULE R03 黑场
    WHEN 视频片段 data-duration < 宿主 data-duration
    THEN 延长片段或降速；VERIFY blackdetect 命中 0 段

RULE R04 补间抢帧
    WHEN 同一元素有第二段 fromTo
    THEN 必加 immediateRender:false；VERIFY 抽帧看 0 秒是否已到终值

RULE R05 扫描线/闪白
    WHEN 补间是「可见 → 不可见」
    THEN 拆成 tl.set(hidden) + tl.to(visible) + tl.to(hidden)
    WHY fromTo 的 from 值在 paused timeline 创建时立即渲染

RULE R06 发光
    WHEN 需要光晕
    THEN 用 text-shadow 或线性渐变；radial-gradient 全片 ≤20 个
    WHY ≥28 个同类元素会让采集层前半段发黑（lint: composition_heavy_overlay_count_high）

RULE R07 层叠
    WHEN 给文字层设 z-index
    THEN 只用正向 1/2/3，不用 -1（无 stacking context 时负值直接消失）

RULE R08 亮背景可读性
    WHEN 底片不压暗且文字压亮部
    THEN -webkit-text-stroke 1.4px rgba(2,6,14,.55) + 5 层深色 text-shadow
    MUST_NOT 用全屏压暗解决（见 S01）

RULE R09 长定格
    WHEN 单镜头静止 >5 秒
    THEN 补 1→1.03 缓推，ease:"none" 覆盖整段

RULE R10 声音
    WHEN MODE = A THEN 旁白归一 −16 LUFS、真峰值 ≤−1 dB、BGM sidechain 压 6–8 dB
    WHEN MODE = B|C THEN BGM −14 LUFS、真峰值 ≤−1 dB、无 sidechain、卡 drop

RULE R11 交付
    WHEN 导出完成
    THEN 技术 + 画面 + 声音三项各记一单；未人工听辨不得写「听感通过」
```

## FLOW

```asc
FLOW F01 全流程
    SELECT MODE per R01
    ASK 比例时长 / 声音策略 / 素材权限 / 事实口径（一次问完，P01）
    STEP 1 文案 → P04 P05 P06 → lint_copy.py（P07）
    STEP 2 素材 → 官方优先（P15）→ 切片（P13）
    STEP 3 工程 → 9:16 宿主 + N 场景，时间轴按 P08
    STEP 4 字效 → text-motion-library 选 5 套以上（P09 P10）
    STEP 5 配音   IF MODE == A → 音色锚 + 分段生成 + −16 LUFS
    STEP 6 混音   IF MODE == A → build_audio_bed.py（闪避）
                  IF MODE == B|C → 单轨 −14 LUFS
    STEP 7 自检 → lint-project（0 error）→ snapshot 抽 8–12 帧 → check_material_reuse.py
    STEP 8 导出（audio:required）→ 三项验收（qa.md）
    STEP 9 交付 → 成片 + 验收页
    OUTPUT 成片 + 验收记录 // TERMINAL
```

## TOOLS

```asc
TOOL lint_copy        PATH scripts/lint_copy.py            USE 文案闸门，红线 0
TOOL split_text       PATH scripts/split_text.py           USE 文案→字级 span + 建议字号
TOOL check_reuse      PATH scripts/check_material_reuse.py USE 素材复用闸门
TOOL build_audio_bed  PATH scripts/build_audio_bed.py      USE BGM 闪避 + 母带
TOOL normalize_lufs   PATH scripts/normalize_lufs.py       USE 批量响度归一
TOOL check_delivery   PATH scripts/check_delivery.sh       USE 黑场/响度/语音窗口体检
TOOL lint_skill       PATH scripts/lint_skill.py           USE 本 skill 自身的确定性 Guard
```

## KNOWLEDGE

```asc
KNOWLEDGE K01 references/script-structure.md      钩子/三刀/金句写法
KNOWLEDGE K02 references/wechat-channels.md       推荐机制→文案动作、交付前 12 问
KNOWLEDGE K03 references/scene-authoring.md       clip 计时契约、补间规范、安全区
KNOWLEDGE K04 references/motion-effects.md        B 模式：不压暗、窗口/转场、切片去重
KNOWLEDGE K05 references/text-motion-library.md   12 套字效 + 轮换纪律
KNOWLEDGE K06 references/voiceover.md             音色锚、情绪指令、响度归一
KNOWLEDGE K07 references/bgm.md                   BGM 生成、闪避参数、无旁白版
KNOWLEDGE K08 references/qa.md                    三项验收与故障对照
```

## 模式差异

| 项 | A 有声讲解片 | B 纯动效卡点片 | C 纯文字动效片 |
| --- | --- | --- | --- |
| 声音 | 旁白 + BGM 闪避 | 只 BGM，卡拍 | 只 BGM，卡拍 |
| 字幕 | 可选 srt | **不生成** | **不生成** |
| 画面 | 图解图形 + 官方素材 | 满屏原片 + 窗口 | 底片极简，字是主角 |
| 字效 | 克制 | 5 套以上轮换 | 8 套以上轮换，字可占屏 70% |
| 时长 | 60–80 s | 60–80 s | 25–45 s（字多，别拖） |

## 硬规则速查

1. `data-duration` 必须 ≥ 宿主时长，少 0.2 s 就是黑边（R03）。
2. 同元素二次补间加 `immediateRender:false`（R04）。
3. 渐变挂动画层，不挂父容器（父级 `background-clip:text` 会让子层提前显形）。
4. 补间选择器写完 grep 一次类名，写错不报错只失效。
5. 导出走工程导出链路，不用渲染器自带 render 子命令。
6. 深色底在淡入淡出时会被 blackdetect 误判，看中帧判性质。
