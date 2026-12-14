# DeepSeek-V4.1-Flash-1214 · 爆款文案与视频策划

方向 01「发布快讯 · 突发爆炸」的完整落地示例。

> 后续用户追加了「把视频做出来」：成片工程在 [video/](video/)，72 秒、模式 A、真正渲染了「是时候展现你的能力了」实测版。上面这份 `copy.md` / `plan.md` 是发布快讯版文案策划；成片版脚本见 [video/script.md](video/script.md)。

## 文件

| 文件 | 内容 |
| --- | --- |
| [facts.md](facts.md) | 官方事实底稿、测试口径、不能写的话 |
| [copy.md](copy.md) | 标题、发布文案、评论区首楼、逐镜文案表 |
| [plan.md](plan.md) | 视频策划：总览、时间轴、逐镜执行、素材、声音、验收、发布 |
| [cues.json](cues.json) | 12 屏时间轴与爆炸预算（120 BPM，72 秒） |
| [video/](video/) | 实测版成片工程：两张用户截图、72 秒 MP4、SRT、封面、脚本与发布文案、可重渲染源文件 |

## 关键数字

- 版本：DeepSeek-V4.1-Flash-1214
- 发布：2026-12-14；官方网页端、APP 与 API 同步变更
- 训练：英伟达 + 昇腾 950DT GPU 联合训练
- 调用：仍用 `deepseek-flash`；调用方式与价格保持不变
- 官方基准：Terminal Bench 4.1 61.1 / Terminal Bench Science 0.1 46.5 / SWE-sweep 13.1 / OSWorld V2.1 83.3 / THU-ResearchMath 65.7
- 测试口径：Coding Agent 用 Claude Code 框架；THU-ResearchMath 为清华 65 道研究级数学题私有集
- 官方来源：<https://api-docs.deepseek.com/zh-cn/updates/>（2026-12-14 条目）

## 验证

在仓库根目录执行：

```sh
python3 scripts/lint_copy.py examples/deepseek-1214/copy.md --duration 72
python3 scripts/check_fx_budget.py examples/deepseek-1214/cues.json
python3 scripts/lint_skill.py
```

期望：文案红线 0；爆炸 5/5、白闪 2/5、突发条 1/1；技能 Guard PASS。

## 还没定的事

- 账号系列名 / 人设 / 期数：当前用《AI 更新拆解》第 01 期占位。
- 女声旁白的音色锚和平台是否要求 AI 配音标识。
- NVIDIA / 昇腾官方素材的可用范围；拿不到授权就走 plan.md 的降级方案。
- 官方页面可能修正数字或补充口径；发布前重抓一次。
