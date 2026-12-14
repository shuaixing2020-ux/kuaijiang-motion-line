# 是时候展现你的能力了 · 72 秒竖屏成片

DeepSeek-V4.1-Flash-1214 的实测短片：把用户给的一句提示和两张真实 DSH 截图，做成一条可发布的 9:16 竖屏视频。

- 成片：[renders/deepseek-1214-final.mp4](renders/deepseek-1214-final.mp4)
- 封面：[renders/cover.jpg](renders/cover.jpg)（由成片 1.4s 抽帧）
- 字幕：[renders/deepseek-1214.srt](renders/deepseek-1214.srt)
- 脚本与发布文案：[script.md](script.md)
- 工程文件：[index.html](index.html)、[cues.json](cues.json)
- 规格：72.00 秒 / 1080×1920 / 30fps / H.264 / AAC 音频

## 画面里真实用到的材料

- [`assets/img/prompt.webp`](assets/img/prompt.webp)：用户给的提示截图（「是时候展现你的能力了」+ 模型选择）。
- [`assets/img/trace-full.webp`](assets/img/trace-full.webp)：用户给的 DSH 工作记录截图；`trace-crop.png` 是用于主画面的裁切。
- `assets/img/official-*.png`：2026-12-14 从 <https://api-docs.deepseek.com/zh-cn/updates/> 抓取的官方更新日志页面，裁成三张原文窗口，用于 S5 / S6 / S7 的画中画证据。
- 余下为 HTML/CSS/GSAP 图形与动效。

## 怎么重做

在仓库根目录安装 Hyperframes 后：

```sh
cd examples/deepseek-1214/video
hyperframes check . --samples 10
hyperframes render . -o renders/deepseek-1214-final.mp4 --quality delivery --low-memory-mode --workers 1
```

本机使用的是 OpenMotion 安装内的 Hyperframes 0.9.7，路径示例：

```sh
~/.local/share/openmotion/apps/0.2.1-cb890dd00f9de235/node_modules/.bin/hyperframes
```

## 音频

`assets/audio/master.wav` 已在工程里，直接渲染即可。需要从零生成时：

```sh
bash scripts/build_audio.sh
```

脚本会：用 edge-tts 生成 12 段女声旁白 → 归一到 −16 LUFS → 生成 120 BPM 原创 BGM → 旁白侧链闪避 → 合成 5 次 impact / 1 次 stamp / 1 次 final sub → 混成 −16 LUFS 母带。需要网络和 `edge-tts`。

## 校验记录

- `hyperframes lint`：0 error（只有「单文件较长」提醒）
- `hyperframes check --samples 10`：0 error；布局、运行时、音频 0 warning；WCAG AA 文本对比度 52/52 通过；Craft 留下 8 条「阅读停留时间 / 小字号」提示，非阻断。
- 画面文字：全片无字幕轨；关键文字就是画面元素。
- 动效预算：5 次爆炸 / 3 次白闪 / 1 次突发条；`cues.json` 通过发布线 `scripts/check_fx_budget.py`；3 处官方原文画中画。
- 成片技术：72.000s / 1080×1920 / 30fps / H.264 yuv420p / AAC 48k stereo；−16.0 LUFS，峰值 −2.1 dBFS；`blackdetect` 无命中；SHA-256 `6992ec23679b7261e90ba3ae2eb036dd0af1c8141acd76c8a088e6d65d08919b`。
- 播放器实测：Chrome 打开后点击播放、播放 6 秒、seek 到 35s / 71.5s、ended、回 0 重播均通过。
- 听感未做人工听辨；可回听 `renders/deepseek-1214-final.mp4` 或 `assets/audio/master.wav`。
- 来源与口径：[script.md](script.md) 顶部的「口径与合规」。

## 说明

- 这条视频的文案、分镜、动效与画面文字由 DeepSeek-V4.1-Flash-1214 在本机 DSH 会话中生成。
- 旁白是 edge-tts 的 Xiaoxiao 女声；BGM 和 SFX 由 `scripts/make_bgm.py` / `make_sfx.py` 本地合成；渲染用 Hyperframes 0.9.7。因此画面右上角有「AI 生成」标识。
- 画面中的官方数字不做 1017 同口径涨幅对比；详见 `../facts.md`。

## 第三方内容

- `assets/gsap.min.js` 是 GSAP 3.15.0，按 GreenSock 的免费许可使用；本仓库其余代码与文档为 MIT。
- `assets/img/prompt.webp`、`assets/img/trace-full.webp` 是用户提供的 DSH 实测截图；`assets/img/official-*.png` 是 DeepSeek API 文档公开页面的截图，仅作为事实引用，版权归 DeepSeek 所有。
- 旁白由 edge-tts 生成；BGM 与 SFX 由本仓库脚本合成，不含外部音乐采样。
