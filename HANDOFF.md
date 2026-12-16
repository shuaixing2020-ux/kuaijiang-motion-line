# 任务交接 · kuaijiang-motion-line

- 日期：2026-12-15
- 仓库：<https://github.com/shuaixing2020-ux/kuaijiang-motion-line>
- 分支：`main`
- 交接对象：接手制作、修改或继续迭代这条产线的人 / Agent

## 0. 一句话

这里放的是一条竖屏动效讲解片的**生产工艺**——选题方向 → 事实底稿 → 文案 → 场景代码 → 配音混音 → 验收，六段都有规则和可执行校验。

**仓库里没有成品。** 没有成片、没有某一期的文案、没有素材、没有字体。任何一期的内容都按当期来源现抓现写，写完再跑闸门；写过的稿子留在自己的项目目录，不入仓。

## 1. 仓库结构

| 层 | 位置 | 作用 |
| --- | --- | --- |
| 主规则 | `SKILL.md` | 生产流程、模式表、硬规则 P/R 编号 |
| 风格 | `references/styles.md` | 两套外观语法：炸场体 `blast` / 考据体 `dossier`；开工四问先选风格、语音情感（E1–E4）、BGM 情感（B1–B5） |
| 方向 | `references/video-directions.md` | 选题切口（发布快讯 / 三刀对比 / 算账 / 清单判据 / 实测复现 / 行业判断） |
| 结构 | `references/script-structure.md` | 60–80 秒的段落骨架与镜头数 |
| 文案 | `references/copy-viral-playbook.md`、`assets/copy-rules.json` | 标题、钩子、发布文案、禁写句式 |
| 画面 | `references/scene-authoring.md`、`assets/scene-skeleton.html`、`assets/index-skeleton.html` | 场景代码契约与工程骨架 |
| 动效 | `references/text-motion-library.md`、`references/motion-effects.md`、`references/explosion-fx.md`、`references/transition-recipes.md` | 字效、转场、爆炸包与其闭合纪律 |
| 声音 | `references/voiceover.md`、`references/voice-emotion.md`、`references/bgm.md` | 分段配音、情绪分档、BGM 闪避与响度目标 |
| 发布 | `references/wechat-channels.md` | 视频号的标题、封面、评论与系列约定 |
| 验收 | `scripts/` | 见第 3 节 |

## 2. 上手顺序

1. 先读 `SKILL.md` 的流程与硬规则；只想知道“一屏放几个字、后段旁白为什么像换了个人”这类问题，读 `references/qa.md`。
2. 选方向：`references/video-directions.md`；方向定了再写文案，不然句子会来回改。
3. 抓事实：官方页面 / 官方公告原文，逐项落到事实底稿，每项带 URL 和抓取日期。数字没有口径不许进片。
4. 写文案：按 `references/script-structure.md` 排段，按 `assets/copy-rules.json` 避禁写句式，写完跑第 3 节的文案闸门。
5. 搭工程：从 `assets/index-skeleton.html` 起，按 `references/scene-authoring.md` 的计时契约排 clip；动效从 `references/text-motion-library.md` 取，不要临场发明。
6. 出声：配音按 `references/voiceover.md` 分段生成，混音按 `references/bgm.md` 的闪避参数与 `scripts/build_audio_bed.py`。
7. 验收：渲染后跑 `scripts/check_delivery.sh`，再人工看抽帧与听一遍，两者都过才算完。

## 3. 命令

```bash
# 仓库自检（改过 SKILL.md / invariants 必跑）
python3 scripts/lint_skill.py .

# 文案闸门
python3 scripts/lint_copy.py <copy.md> --duration 68
python3 scripts/check_copy_repeat.py <copy.md>

# 动效预算
python3 scripts/check_fx_budget.py <cues.json>

# 素材复用检查（同一张图不许在两屏当主画面）
python3 scripts/check_material_reuse.py <copy.md>

# 成片体检：规格 / 时长 / 响度 / 语音窗口
bash scripts/check_delivery.sh final.mp4 --duration 68 --expect 1080x1920 --at 1,20,33,45,58,67

# 音轨合成 + 响度归一
python3 scripts/build_audio_bed.py --voice vo1.wav@0 vo2.wav@9.4 ... --bgm bgm.wav --total 68 --outdir 成片音轨
python3 scripts/normalize_lufs.py <in.wav> --target -16
```

## 4. 已知限制

- 场景骨架依赖 hyperframes 的 clip 属性约定（`data-composition-*` / `data-track-index`）；换渲染器要改写宿主与时间轴对接层。
- `scripts/check_delivery.sh` 的语音窗口检测用固定阈值，BGM 很响时要调 `noise=-34dB`。
- 「官方素材优先」只能靠人判断：脚本不校验素材来源，角标与脚注要自己核。
- 技能正文不含成片、音乐与字体；`assets/gsap.min.js`（gsap 官网免费版即可）与 Noto Sans SC 字体需自行放入 `assets/`，字体按各自许可使用。
- 响度与真峰值脚本只报数，不判断“好不好听”；听感必须人耳过一遍，别写“听感通过”糊过去（`assets/skill-invariants.json` 里这条是禁令）。

## 5. 红线

- 一屏一个判断。两句话抢同一屏，观众一句都记不住。
- 数字必须带口径：谁测的、用什么框架、样本多少、有没有脚注。缺一项就不进片。
- 结论句不写成信源。官方的说法是证据，你的判断是判断，两者在画面上要能分开。
- 不给无法验证的完成声明：没渲染、没量响度、没抽帧，就不说“已完成”。