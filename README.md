# 快讲 · 竖屏动效讲解片生产线（kuaijiang-motion-line）

一条把「某个产品发布 / 一组参数」做成 **60–75 秒竖屏 9:16 动效讲解片**的可复用工艺流程，包含文案结构、场景代码契约、逐段配音、BGM 闪避和验收脚本。

不是模板素材包，是一套**判断标准 + 可执行脚本**：告诉你一屏放几个字、补间为什么会黑场、后段旁白为什么听起来像换了个人，并把混音那几行 ffmpeg 直接给出来。

实测产出：68 秒 / 1080×1920 / 30fps / H.264 + AAC，整片 −16.3 LUFS、真峰值 −2.9 dB。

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
| 两个 Python 脚本 | `python3`（仅标准库，调用 ffmpeg） |
| 抽帧联系表（可选） | `pip install pillow` |
| 场景运行 | 任意 hyperframes 兼容工程（OpenMotion 等），或直接用浏览器打开骨架看动画 |

## 怎么用

```
1. 问清四件事   比例时长 / 声音方案 / 素材权限 / 事实口径
2. 写文案       钩子 → 三刀 → 换赛道 → 金句（逐场景表），过 lint_copy.py 闸门
3. 抓官方素材   官网原图、官方样片；每条数字留 URL
4. 搭场景       一个宿主 + N 个场景，原生 HTML/CSS/GSAP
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
| [references/voiceover.md](references/voiceover.md) | 分段生产、A2A 音色锚、逐段情绪指令、atempo 边界、响度归一 |
| [references/bgm.md](references/bgm.md) | 生成 prompt、中频挖洞、闪避参数表、电平目标 |
| [references/qa.md](references/qa.md) | 三项验收清单、故障对照表、交付记录模板 |
| `assets/copy-rules.json` | 结构化文案规则：权重顺序、必挂元素、红线词表、AI 标注规格 |
| `scripts/lint_copy.py` | 文案闸门：红线词、客套开头、可存物、转发理由、评论钩子、AI 标注 |
| `scripts/normalize_lufs.py` | 批量归一化 + 段间密度体检 |
| `scripts/build_audio_bed.py` | 旁白床 + BGM 对齐/闪避/试混一条命令 |
| `scripts/check_delivery.sh` | 黑场、响度、语音窗口、抽帧联系表 |

## 两个脚本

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
```

`build_audio_bed.py` 输出三个文件：`voice_bed.wav`（纯旁白）、`bgm_ducked.wav`（已闪避的纯 BGM，作为独立音轨进工程，方便以后单独调）、`preview_mix.wav`（母带试混，只用来量响度，不进工程）。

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
- 本仓库不含成片、音乐与字体。骨架里引用的 `assets/gsap.min.js`（gsap 官网免费版即可）与 Noto Sans SC 字体需自行放入 `assets/`，字体按各自许可使用。

## 许可

代码与文档 MIT，见 [LICENSE](LICENSE)。工艺判断部分随便用，出事别找我。
