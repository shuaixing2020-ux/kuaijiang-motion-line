# 快讲 · 竖屏动效讲解片生产线（kuaijiang-motion-line）

一条把「某个产品发布 / 一组参数」做成 **60–75 秒竖屏 9:16 动效讲解片**的可复用工艺流程，包含文案结构、场景代码契约、逐段配音、BGM 闪避和验收脚本。

不是模板素材包，是一套**判断标准 + 可执行脚本**：告诉你一屏放几个字、补间为什么会黑场、后段旁白为什么听起来像换了个人，并把混音那几行 ffmpeg 直接给出来。

实测产出（四支）：
- 68 秒 / 1080×1920 / 30fps，−16.3 LUFS / 峰值 −2.9 dB（有声讲解片）
- 76 秒 恭迎体·无配音 BGM 版（纯动效）
- 45.5 秒 炸裂版 · 女声口播 + 战斗 BGM：16 屏 / 18 套字效 / 3 类转场 / 9 段实拍 / −16.5 LUFS / 峰值 −3.5 dBTP
- 72.0 秒 实测版 DeepSeek-V4.1-Flash-1214：12 屏 / 9 套主字效 / 5 次爆炸 / 3 处画中画 / −16.0 LUFS / 峰值 −2.1 dBFS（[video/](examples/deepseek-1214/video/README.md)）

## 三种模式

| 模式 | 声音 | 字幕 | 画面 | 时长 |
| --- | --- | --- | --- | --- |
| **A 有声讲解片** | 旁白 + BGM 闪避 | 可选 srt | 图解图形 + 官方素材 | 60–80 s |
| **B 纯动效卡点片** | 只 BGM，卡拍 | 不生成 | 满屏原片（不压暗）+ 大图窗口 | 60–80 s |
| **C 纯文字动效片** | 只 BGM，卡拍 | 不生成 | 底片极简，字即画面 | 25–45 s |

B/C 模式没有第二层文字：片子里出现的字就是画面元素，不再额外挂字幕轨。

模式之上还有一层**视频方向**：模式管声音 / 字幕 / 画面工艺，方向管选题切口。见 [references/video-directions.md](references/video-directions.md)。

## 本版新增：批注体 + 小号系统

这一版解决的是「防翻车之后的另一半」：让一个没粉丝的号被记住。

- **批注体视觉**：墨黑与纸白交替，一个信号红当判词，手写批注当动效语法。五种版式（L1 居中判词 / L2 数字出血 / L3 证据台面 / L4 账单对账 / L5 竖排金句）+ 八种批注动作（N01 圈出 / N02 划掉改写 / N03 墨渗 / N04 胶带贴证 / N05 账单打印 / N06 数字出血 / N07 小字放大镜 / N08 停拍）。见 [references/annotated-style.md](references/annotated-style.md)。
- **小号文案系统**：三个非对称优势（切口 / 立场 / 证据）、六个钩子引擎 H1–H6、四个新主结构 C11–C14（读小字 / 立场四拍 / 纠偏弧线 / 对账体），外加三件交付物：转发台词、站队提问、人设口吻卡。
- **方向排序改了**：冷启动号默认 05 实测 / 04 清单，01 发布快讯降为「抢得到时间差时」才用。
- **反重复闸门升级**：连「不是 A，是 B」这种 AI 句式也计数（全片 ≤1 次），口水词补到 21 个。
- **新增三个 Guard**：`check_copy_repeat.py`（重跑示例，旧的「第 N 刀」×6 已修）、`check_voice.py`（钩子带数字/具名、判词、屏字数、转发台词）、`check_layout_variety.py`（版式 ≥4 种、不连 3 屏同版）。

## 上一版：视频方向 + 突发爆炸

- **六种爆款方向**：发布快讯 · 突发爆炸 / 三刀对比 / 算账 / 清单判据 / 实测复现 / 行业判断；先选方向，再写文案。
- **发布快讯事实底稿**：版本全名、日期、训练/供应主体、渠道、调用名、价格、基准、测试口径，每项带官方 URL 才准进片。
- **突发爆炸动效库 EX01–EX08**：突发条拍入、全屏白闪、冲击波、碎片爆散、爆炸星芒、屏幕震击、数字砸落、放射速度线；含层序、闭合纪律和音效分层，见 [references/explosion-fx.md](references/explosion-fx.md)。
- **爆炸预算 Guard** `scripts/check_fx_budget.py`：把「一集 ≤5 次、单次 ≤0.6 s、白闪 ≤0.12 s 且间隔 ≥0.5 s、突发条只在前 3 秒」变成可执行检查。
- **完整落地示例** [examples/deepseek-1214/](examples/deepseek-1214/README.md)：DeepSeek-V4.1-Flash-1214，模式 A，72 秒，120 BPM；事实底稿、逐镜文案、分镜时间轴、素材清单与 `cues.json` 全在。

## 上一版：动效炸裂包

上一版只教"不压暗 + 字级弹入"，这一版把**炸场**这一步补齐，全部来自实拍返工：

- **3 类常驻转场层**（圆形 iris / 白闪 / 光条扫过），含"扩了必须收回"的闭合纪律，写法见 `references/transition-recipes.md`。
- **18 套字效**：新增故障 RGB 抖动、光环炸开、风车旋转、蒸发、乱码聚拢、色相旋转，参数全部平铺可直接粘贴。
- **开场三屏炸裂结构**：认知否定 → 三连否定 → 反转揭晓，6 秒内讲完（P17）。
- **重点词重音**：数字与反转词 ≥1.4 倍字号、单独换色、配音同步重读（P18）。
- **字号自适应公式**：中文 1.0、拉丁 0.62、可用宽 820、行内 nowrap、逐行递减 0.86（R16）。
- **真浏览器探针** `scripts/probe_timeline.cjs`：lint 过了不代表能渲染——跑一遍就知道 `window.__timelines` 有没有注册、每个时刻是不是只有一屏可见、页面有没有抛错。

第 7 条不是洁癖。这轮实测踩到两个**静默失败**：

1. 字效名拼错（`spiral` 不在白名单）→ 生成器输出 `{None}` → 脚本 `ReferenceError` → timeline 根本没注册 → 18 帧抽出来全是第一屏，lint 却是 0 error 0 warning。
2. 圆形遮罩扩到 140% 后没收回 → 第 3 秒起整片变成一张品红海报。

两个都只能靠"真的打开浏览器看一眼"发现，所以把它做成了脚本。

## 关于 ASC

`SKILL.md` 按 [AI-Native Skill Compiler（ASC）](https://github.com/TeleAI-TeleAgent/ai-native-skill-compiler) 的 IR 结构手工编译：`GOAL / SAFETY / POLICY / RULES / FLOW / TOOLS / KNOWLEDGE` 七段，规则带 `P/R/S` 稳定编号，禁令写成 `MUST_NOT`，流程写成伪代码。`scripts/lint_skill.py` 就是 ASC「确定性 Guard」的落地版：改完文档跑一遍，数值、路径、禁令、色值丢一条就报错。

为什么不是直接喂给 ASC 跑：ASC 的 LLM 引擎需要 API key；无 key 时退到 heuristic 引擎，对中文散文会误判极性（实测把「B 模式不要再问音色」编译成了 `MUST_NOT`），产物不可用。所以采用它的**格式与校验**，不用它的**自动改写**。



## 它解决什么

做科技类竖屏讲解片，翻来覆去就四个坑：

1. **文案写成科普**——前 3 秒没有冲突，观众划走。
2. **画面像 PPT**——没有数据图形，只有大字和产品截图。
3. **声音像两个人**——为了「有感情」把后段压慢压低，跟前面断裂。
4. **导出成品有黑边/黑场**——场景被拉长，里面的视频片段没跟着拉长。

这条线把四件事都钉成规则，附脚本和骨架，照做就不会重复踩。

## 安装

这个目录本身就是一个 skill 包：

```sh
git clone https://github.com/shuaixing2020-ux/kuaijiang-motion-line.git
cp -R kuaijiang-motion-line ~/.agents/skills/
```

放进支持 `SKILL.md` 约定的 skill 目录即可被自动加载；也可以直接当文档读，`references/` 下的内容不依赖任何特定工具。

**依赖**

| 用途 | 依赖 |
| --- | --- |
| 混音 / 响度 / 抽帧 / 黑场检测 | `ffmpeg` + `ffprobe`（8.0 实测通过，6.0+ 可用） |
| Python 脚本 | `python3`（仅标准库；音频脚本调用 ffmpeg） |
| 抽帧联系表（可选） | `pip install pillow` |
| 场景运行 | 任意 hyperframes 兼容工程（OpenMotion 等），或直接用浏览器打开骨架看动画 |

## 怎么用

```
1. 定模式选方向 比例时长 / 声音方案 / 素材权限 / 事实口径；发布快讯先填事实底稿
2. 写文案       钩子 → 三刀 → 换赛道 → 金句（逐场景表），过 lint_copy.py 闸门
3. 抓官方素材   官网原图、官方样片；每条数字留 URL
4. 搭场景       一个宿主 + N 个场景，原生 HTML/CSS/GSAP；爆炸按 explosion-fx 排并跑预算校验
5. 生成旁白     一段一个文件，A2A 锚音色，归一 −16 LUFS
6. 做 BGM       器乐铺底 + 挖中频 + sidechain 闪避
7. 导出验收     技术 14 项 / 画面无黑场 / 声音三数 / 播放器实测
```

详细规则在 [`SKILL.md`](SKILL.md)，各环节在 `references/`：

| 文件 | 内容 |
| --- | --- |
| [references/script-structure.md](references/script-structure.md) | 七段骨架、句式、1080×1920 文字安全区、文案表模板、反例 |
| [references/wechat-channels.md](references/wechat-channels.md) | 视频号推荐机制→文案动作：权重排序、可存物位、转发理由、红线、交付前 12 问 |
| [references/scene-authoring.md](references/scene-authoring.md) | clip 属性契约、六个必踩的坑、字体本地化、抽帧自检 |
| [references/motion-effects.md](references/motion-effects.md) | B 模式：满屏不压暗、窗口/转场/抓取入画、切片去重、三个引擎级坑 |
| [references/text-motion-library.md](references/text-motion-library.md) | 18 套字效（弹入/遮罩上推/切片/翻牌/由散到聚/扫光…）+ 轮换纪律 |
| [references/video-directions.md](references/video-directions.md) | 六种爆款方向、发布快讯事实底稿、口径红线、标题模板 |
| [references/explosion-fx.md](references/explosion-fx.md) | EX01–EX08 突发爆炸配方、层序、闭合、音效、cues 校验 |
| [references/voiceover.md](references/voiceover.md) | 分段生产、A2A 音色锚、逐段情绪指令、atempo 边界、响度归一 |
| [references/voice-emotion.md](references/voice-emotion.md) | E1–E4 情绪分档（题材→强度）、峰值点位置、四旋钮、BGM 让位与闪避参数 |
| [references/copy-viral-playbook.md](references/copy-viral-playbook.md) | C01–C14 爆款结构库、H1–H6 钩子引擎、小号三优势、转发台词/站队提问/人设口吻卡、反重复纪律 |
| [examples/annotated-01/plan.md](examples/annotated-01/plan.md) | 批注体首条成稿：68s 吸粉片《拆片台 01》，四问清单可存卡 + N01–N07 七种批注 |
| [references/annotated-style.md](references/annotated-style.md) | 批注体：ink/paper/signal 三常量、三声部字体、L1–L5 版式、N01–N08 批注动效、纸纹与拟物音、同系列异构 |
| [references/bgm.md](references/bgm.md) | 生成 prompt、中频挖洞、闪避参数表、无旁白版电平、drop 对齐 |
| [references/qa.md](references/qa.md) | 三项验收清单、故障对照表、无配音版替换项、交付记录模板 |
| `assets/copy-rules.json` | 结构化文案规则：权重顺序、必挂元素、红线词表、AI 标注规格 |
| `assets/skill-invariants.json` | 确定性 Guard 白名单：必须保留的数值、路径、禁令、色值 |
| `scripts/lint_copy.py` | 文案闸门：红线词、客套开头、可存物、转发理由、评论钩子、AI 标注 |
| `scripts/split_text.py` | 文案→字级 `span.ch`/`span.kw`，按最长行给建议字号 |
| `scripts/check_material_reuse.py` | 素材复用闸门：同一 `src` 出现 >1 次即报错 |
| `scripts/lint_skill.py` | 本 skill 自身的确定性 Guard：七段完整、数值/路径/禁令未丢 |
| `scripts/check_fx_budget.py` | 爆炸预算 Guard：次数 / 时长 / 白闪间隔 / 突发条位次 / 拍点 |
| `scripts/check_copy_repeat.py` | 反重复 Guard：序号模板、口水词、4/5-gram、「不是 A，是 B」AI 句式 |
| `scripts/check_voice.py` | 钩子（数字/具名）、判词、屏字数、转发台词、站队提问、口吻禁用词 |
| `scripts/check_layout_variety.py` | 版式多样性：≥4 种、不连 3 屏同版、批注语义覆盖 |
| `scripts/normalize_lufs.py` | 批量归一化 + 段间密度体检 |
| `scripts/build_audio_bed.py` | 旁白床 + BGM 对齐/闪避/试混一条命令 |
| `scripts/check_delivery.sh` | 黑场、响度、语音窗口、抽帧联系表 |

## 脚本怎么跑

```sh
# 1) 旁白归一化到 -16 LUFS，并把段间 mean RMS 差报出来（>1.5 dB 就是听感不一致的信号）
python3 scripts/normalize_lufs.py 原声/*.wav --outdir 成片音轨 --target -16

# 2) 组装：旁白按时码落位，BGM 自动对齐片长、挖中频、跟旁白闪避
python3 scripts/build_audio_bed.py \
  --voice vo1.wav@0.10 vo2.wav@4.62 vo3.wav@11.55 vo4.wav@26.99 \
          vo5.wav@40.13 vo6.wav@49.58 vo7.wav@59.02 \
  --bgm bgm_raw.wav --total 68 --outdir 成片音轨 --bgm-gain -5.9 --duck 7

# 3) 成片体检
bash scripts/check_delivery.sh final.mp4 --duration 68 --expect 1080x1920 --at 1,20,33,45,58,67

# 4) 爆炸预算（示例 cues；自己排片时换成你的 cues.json）
python3 scripts/check_fx_budget.py examples/deepseek-1214/cues.json
```

`build_audio_bed.py` 输出三个文件：`voice_bed.wav`（纯旁白）、`bgm_ducked.wav`（已闪避的纯 BGM，作为独立音轨进工程，方便以后单独调）、`preview_mix.wav`（母带试混，只用来量响度，不进工程）。

## 示例：DeepSeek-V4.1-Flash-1214

[examples/deepseek-1214/](examples/deepseek-1214/README.md) 是方向 01 的完整落地；其中 [video/](examples/deepseek-1214/video/README.md) 是用户追加「把视频做出来」后真正渲染的 72 秒实测版成片工程（两张用户截图 + 官方原文窗口 + 突发爆炸动效）。发布快讯版文案与策划如下：

- 事实底稿 `facts.md`：官方原文、测试框架、私有集口径、不能写的话。
- 文案 `copy.md`：5 个标题、发布文案、首评、12 镜逐镜文案表。
- 策划 `plan.md`：总览、120 BPM 时间轴、逐镜执行、素材、声音、验收、发布。
- 预算 `cues.json`：5 次爆炸 / 2 次白闪 / 1 次突发条，可直接跑 `check_fx_budget.py`。

官方事实来源：<https://api-docs.deepseek.com/zh-cn/updates/>（2026-12-14 条目）。

## 实测基准（68 秒那片）

| 项 | 值 |
| --- | --- |
| 时长 / 规格 | 68.00s / 1080×1920 / 30fps / 2040 帧 |
| 整片响度 | −16.3 LUFS，真峰值 −2.9 dBFS |
| 七段旁白 | 段间 mean RMS 差 ≤1.4 dB |
| BGM 在空隙 / 说话时 | −26.4 dB / −33 dB |
| 闪避参数 | threshold 0.05、ratio 7、attack 20ms、release 380ms |

## 已知限制

- 场景骨架依赖 hyperframes 的 clip 属性约定（`data-composition-*` / `data-track-index`）；换别的渲染器要改写宿主与时间轴对接层。
- `scripts/check_delivery.sh` 的语音窗口检测用固定阈值，BGM 很响时要调 `noise=-34dB`。
- 「官方素材优先」这条只能靠人判断：脚本不校验素材来源，角标与脚注要自己核。
- 技能正文不含成片、音乐与字体；本仓库只附带一个示例成片（`examples/deepseek-1214/video/renders/deepseek-1214-final.mp4`）。骨架里引用的 `assets/gsap.min.js`（gsap 官网免费版即可）与 Noto Sans SC 字体需自行放入 `assets/`，字体按各自许可使用。
- `examples/deepseek-1214/` 的 `copy.md` / `plan.md` 是发布快讯版文案策划；后续追加的实测版成片工程在 `video/`，里面带了用户两张截图、官方页面截图、TTS 与本地合成 BGM。官方数字以发布当日页面为准，页面若修订要重抓。

## 许可

代码与文档 MIT，见 [LICENSE](LICENSE)。工艺判断部分随便用，出事别找我。
