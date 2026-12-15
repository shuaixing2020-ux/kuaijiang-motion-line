# 任务交接 · kuaijiang-motion-line / DeepSeek-V4.1-Flash-1214

- 日期：2026-12-14
- 仓库：<https://github.com/shuaixing2020-ux/kuaijiang-motion-line>
- 成片基线提交：`4688e21`
- 当前分支：`main`
- 交接对象：接手发布、修改或继续制作的人 / Agent

## 0. 一句话交接

用户给了一句「是时候展现你的能力了」和两张 DSH 实测截图，要求用 `kuaijiang-motion-line` 做一个关于 DeepSeek-V4.1-Flash-1214 的爆款竖屏视频。现在已完成：**技能优化、发布快讯版文案策划、实测版 72 秒成片、成片工程与素材全部入仓**。

## 1. 当前状态

| 事项 | 状态 | 位置 |
| --- | --- | --- |
| 技能视频方向 / 突发爆炸动效包 | 已完成 | `SKILL.md`、`references/video-directions.md`、`references/explosion-fx.md` |
| 爆炸预算脚本 + 文案 lint 修复 | 已完成 | `scripts/check_fx_budget.py`、`scripts/lint_copy.py` |
| 发布快讯版文案 / 策划 | 已完成 | `examples/deepseek-1214/copy.md`、`plan.md`、`facts.md`、`cues.json` |
| 实测版视频工程 | 已完成 | `examples/deepseek-1214/video/` |
| 实测版成片 | 已渲染并验证 | `examples/deepseek-1214/video/renders/deepseek-1214-final.mp4` |
| 封面 / SRT | 已生成 | `video/renders/cover.jpg`、`video/renders/deepseek-1214.srt` |
| 用户两张截图入片 | 已完成 | `video/assets/img/prompt*.png`、`trace-*.png` |
| GitHub | 已推送 | `main`，见顶部提交 |

**还没做的只有三件事**：人工听辨、确认账号系列名/发布平台、决定是否要横版或无口播变体。见第 6 节。

## 2. 先看哪些文件

1. `SKILL.md`：整条生产线的规则与流程。
2. `references/video-directions.md`：六种爆款方向，方向 01 是发布快讯 · 突发爆炸。
3. `references/explosion-fx.md`：EX01–EX08 爆炸动效、层序、闭合、预算。
4. `examples/deepseek-1214/video/README.md`：成片工程入口、重建命令、校验记录。
5. `examples/deepseek-1214/video/script.md`：成片脚本、标题、发布文案、评论区首楼、口径与合规。
6. `examples/deepseek-1214/video/cues.json`：成片 12 屏时间轴、转场、爆炸/白闪预算。
7. `examples/deepseek-1214/facts.md`：官方事实底稿。

> 注意：`examples/deepseek-1214/copy.md` / `plan.md` 是**发布快讯版**文案策划（最初交付）；实际成片用的是 `video/script.md` 的**实测版**脚本，两条线不是同一份。`examples/deepseek-1214/cues.json` 与 `video/cues.json` 也是两套，不要把时间码混用。

## 3. 成片内容与实测素材

成片标题：**是时候展现你的能力了：DeepSeek 1214 自己做了一条视频**（备选标题见 `video/script.md`）。

- 时长 / 规格：72.000 秒 / 1080×1920 / 30fps / 12 屏 / 120 BPM。
- 旁白：Xiaoxiao 女声（edge-tts，+10%）；BGM：原创 120 BPM 深色电子乐；SFX：5 次 impact + 1 次 stamp + 1 次 final sub；最终混音 −16.0 LUFS，峰值 −2.1 dBFS。
- 动效：5 次爆炸、3 次白闪、1 次突发条、3 处官方原文画中画、9 套主字效（另有 S2 的 T13 强调）。
- 画面右上角全程带「AI 生成」标识。
- 三刀：Terminal Bench 4.1 61.1 / OSWorld V2.1 83.3 / THU-ResearchMath 65.7；可存卡里是全部 5 个官方数字。
- 结尾：金句「比的不是谁写得快，是谁能把一件事干完」+「转给那个正在折腾 Agent 的同事」+ 开放提问 + 《AI 更新拆解》第 01 期 + 下一条预告「实测它的 Computer Use」。

两张用户截图的使用方式：

- 用户图 1（DSH 工作记录，1 轮 9 步、用时 1 分 9 秒）→ S2「真实工作记录」主画面 + S9 回执缩略图。
- 用户图 2（提示「是时候展现你的能力了」+ 模型选择 `1214 DeepSeek-V4.1-Flash Max`）→ S1「真实输入」主卡 + S9 回执缩略图。
- 图 2 的裁剪版 `assets/img/prompt-crop@2x.png` 裁掉了上方空白并框出模型选择行；原图第一字符有轻微裁切，所以片内 S1 字幕补了完整句子「你只说了：是时候展现你的能力了」。
- 官方页面截图是在 2026-12-14 从 <https://api-docs.deepseek.com/zh-cn/updates/> 抓取的，裁成 `official-bench.png` / `official-cua.png` / `official-math.png`，只在事实画面中作画中画证据。

## 4. 快速上手

### 只看成片 / 发布

直接使用：

```text
examples/deepseek-1214/video/renders/deepseek-1214-final.mp4
examples/deepseek-1214/video/renders/cover.jpg
examples/deepseek-1214/video/renders/deepseek-1214.srt
```

标题、发布文案、首评都在 `examples/deepseek-1214/video/script.md`。成片已带旁白，无额外字幕轨；SRT 按平台需要单独上传。

### 需要改视频

在仓库根目录：

```sh
cd examples/deepseek-1214/video
hyperframes check . --samples 10
hyperframes render . -o renders/deepseek-1214-final.mp4 \
  --quality delivery --low-memory-mode --workers 1
```

本机使用的 Hyperframes 可执行文件在 OpenMotion 安装目录内：

```sh
~/.local/share/openmotion/apps/0.2.1-cb890dd00f9de235/node_modules/.bin/hyperframes
```

### 需要重生成音频

```sh
cd examples/deepseek-1214/video
bash scripts/build_audio.sh
```

依赖：`python3`、`edge-tts`（需要网络）、`numpy`、`ffmpeg` / `ffprobe`。会重新生成 12 段旁白、BGM、SFX 和 `assets/audio/master.wav`。如果只改画面、不改旁白和音乐，无需跑这一步。

### 校验命令

```sh
# 仓库根目录
python3 scripts/lint_skill.py
python3 scripts/lint_copy.py examples/deepseek-1214/copy.md --duration 72
python3 scripts/lint_copy.py examples/deepseek-1214/video/script.md --duration 72
python3 scripts/check_copy_repeat.py examples/deepseek-1214/video/script.md   # 反重复：序号模板/口水词/AI 句式
python3 scripts/check_copy_repeat.py examples/deepseek-1214/copy.md
python3 scripts/check_voice.py examples/deepseek-1214/copy.md                # 钩子带数字/具名、判词、屏字数
python3 scripts/check_layout_variety.py examples/deepseek-1214/copy.md       # 版式 ≥4 种（旧版无 L 列会提示加列）
python3 scripts/lint_copy.py examples/annotated-01/plan.md --duration 72      # 批注体首条：红线/可存物/转发/系列锚
python3 scripts/check_layout_variety.py examples/annotated-01/plan.md         # L1–L5 全覆盖、无连 3 屏同版
python3 scripts/check_fx_budget.py examples/deepseek-1214/video/cues.json
bash scripts/check_delivery.sh \
  examples/deepseek-1214/video/renders/deepseek-1214-final.mp4 \
  --duration 72 --expect 1080x1920
```

## 5. 已有验收记录

成片（2026-12-14）：

- 文件大小 22,810,726 bytes；SHA-256 `6992ec23679b7261e90ba3ae2eb036dd0af1c8141acd76c8a088e6d65d08919b`。
- 72.000s / 1080×1920 / 30fps / H.264 yuv420p / AAC 48k stereo；`blackdetect` 无命中。
- −16.0 LUFS，峰值 −2.1 dBFS。
- Chrome 实际播放：点击播放 → 推 6s → seek 35s / 71.5s → ended → 回 0 重播，全部通过。
- `hyperframes check --samples 10`：0 error；布局 / 运行时 / 音频无错误；WCAG AA 文本对比度 52/52 通过；Craft 有 8 条「阅读停留时间 / 小字号」提示，非阻断。
- `hyperframes lint`：0 error，1 条「单文件较长」警告。
- `lint_copy.py video/script.md`：红线 0 / 警告 0。
- `check_copy_repeat.py video/script.md`：PASS（序号模板 0 次、口水词 0 个、AI 句式 1 次 WARN）。
- `check_copy_repeat.py copy.md`：PASS（同上）。
- `check_fx_budget.py video/cues.json`：PASS（12 屏 / 爆炸 5/5 / 白闪 3/5 / 突发条 1/1 / 72.00s）。
- **听感未做人工听辨**；技术指标通过不等于听感通过。

音色 / BGM 相关事实：旁白是合成女声，不是真人录音，也不是 DeepSeek TTS；BGM/SFX 是本仓库脚本用 numpy 合成的，不含外部音乐采样。

## 6. 待办与待确认

1. **人工听一遍**：重点听 `DeepSeek-V4.1-Flash-1214`、`昇腾950DT`、`OSWorld V2.1`、`THU-ResearchMath` 的读法，以及 7.5s / 19.0s / 25.5s / 32.5s 爆炸点是否压住人声。如需改音色，改 `scripts/gen_voice.py` 的 `VOICE` / `RATE`，重跑音频脚本和渲染。
2. **账号信息**：当前用《AI 更新拆解》第 01 期占位；下一条预告「实测它的 Computer Use」也是占位，按实际账号替换。
3. **发布平台规则**：当前画面右上角有「AI 生成」标识；如果平台要求对 AI 配音额外标记，可按平台规则另加角标。不要去掉现有标识来「显得真实」。
4. **标题 / 首评**：`video/script.md` 有 4 个标题和首评，可直接用；首评建议「如果只能给 1214 一句提示，你最想让它替你干哪件事？」。
5. **可选变体**：16:9 横版、无口播 B 模式（删旁白、BGM 单轨 −14 LUFS、切点锁 120 BPM）或不同封面，都可在本工程上派生。
6. **素材更新**：官方更新日志页面数字可能修订；若用户要求重发，先重抓页面再改数字和截图。用户若提供更清晰的提示原图，可替换图 2 后重裁，当前图第一字符有轻微裁切。
7. **仓库体积**：成片 22.8MB + `master.wav` 13MB 已入仓，仓库比之前大；后续再加大视频建议转 GitHub Release，不要继续堆二进制。
8. **OpenMotion Studio**：这个成片是独立 Hyperframes CLI 工程，没有挂进 OpenMotion Studio 的项目列表；如需在 Studio 里继续编辑，需要先作为新项目导入。

## 7. 口径红线（改稿时不要碰）

- 官方事实只用 <https://api-docs.deepseek.com/zh-cn/updates/>（2026-12-14 条目）和 `examples/deepseek-1214/facts.md`；没有 URL 的数字不进片。
- 不写 1017 对比涨幅（官方没给同口径分数）；不把 Terminal-Bench 4.0 和 Terminal Bench 4.1 直接相减。
- 训练写「英伟达 + 昇腾 950DT 联合训练」，不写「各占一半」或「完全国产」。
- API 写「调用方式与价格不变，仍使用 `deepseek-flash`」，不扩大成全部模型。
- CUA 要带「需授权 / 借助 Agent 框架」，不写「接管你的电脑」。
- 不把用户两张图替换成 AI 重绘版；要保留「实测」证据属性。
- 不改掉「AI 生成」标识；不恢复全屏压暗；不突破 5 次爆炸 / 3 次白闪的预算。

## 8. 最近提交

```text
4688e21 feat(example): 完成 DeepSeek 1214 实测成片「是时候展现你的能力了」
3a757e4 docs(example): 校正字效套数并补 S2 的 T13 强调
3cc0c97 docs(example): 补充 DeepSeek 1214 策划的规则依据
c9475e3 feat(motion): 视频方向 + 突发爆炸动效包；补 DeepSeek 1214 文案策划示例
```

## 9. 交接完成标准

- **只发布**：确认标题 / 首评 / 账号系列名，上传 `deepseek-1214-final.mp4`、`cover.jpg`，按需上传 SRT；任务完成。
- **继续改**：改 `video/index.html` / `video/cues.json` / `video/script.md` 后，重跑第 4 节校验并重新渲染；更新 `video/script.md` 的成片记录。
- 如果只拿到成片没有工程：工程在 `examples/deepseek-1214/video/`，所有素材（GSAP、图片、最终音频、脚本）都在其中；不要从 MP4 反推。
