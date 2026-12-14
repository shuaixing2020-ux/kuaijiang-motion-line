# DeepSeek-V4.1-Flash-1214 官方事实底稿

- 官方来源：DeepSeek API 文档《更新日志》
- 中文页：<https://api-docs.deepseek.com/zh-cn/updates/>
- 英文页：<https://api-docs.deepseek.com/updates/>
- 核对时间：2026-12-14（Asia/Shanghai）
- 说明：下面只抄官方公开原文；片子只引用这张表里的字段。

## 发布信息

| 字段 | 官方原文（中文页） | 进片口径 |
| --- | --- | --- |
| 发布日期 | 时间：2026-12-14 | 12 月 14 日更新 |
| 版本全名 | DeepSeek-V4.1-Flash-1214 | 全名保留，屏幕可拆行 |
| 训练主体 | DeepSeek V4.1 Flash 通过英伟达和昇腾 950DT GPU 联合训练 | 「英伟达 + 昇腾 950DT 联合训练」 |
| 上线范围 | 官方网页端、APP 与 API 模型已同步变更为新模型 | 网页、App、API 同步 |
| API 调用 | API 调用方式保持不变，仍使用 `deepseek-flash` 即可访问最新模型 | 调用方式不变，模型名仍是 `deepseek-flash` |
| 价格 | API 调用方式与价格保持不变 | 价格不变（只限官方点名的这个模型口径） |
| 相对上一版 | 相比 DeepSeek-V4.1-Flash-1017，新模型在各基准测试中取得了显著提升 | 只作官方转述；本页未列 1017 同口径分数，不写涨幅 |

## 官方基准（1214）

| Benchmark | 分数 | 官方备注 |
| --- | --- | --- |
| Terminal Bench 4.1 | 61.1 | 编码 Agent 分数 |
| Terminal Bench Science 0.1 | 46.5 | 编码 Agent 分数 |
| SWE-sweep | 13.1 | 编码 Agent 分数 |
| OSWorld V2.1 | 83.3 | 电脑操作 / Computer Use |
| THU-ResearchMath | 65.7 | 清华大学 65 道研究级数学问题的私有测试集 |

官方补充口径：

- v4.1-flash-1214 的 coding agent 分数通过 Claude Code 框架测试得到。
- THU-ResearchMath 的原始出处说明：THU-ResearchMath is a private test set of 65 research-level math problems from Tsinghua University；中文页写作「来自清华大学的 65 道研究级数学问题的私有测试集」。
- 官方说「相比 1017 在各基准测试中取得了显著提升」，但本页没有列出 1017 的同口径分数。**因此片子不写百分比涨幅、不做 1017 对比柱状图。**

## 能力描述

| 字段 | 官方原文 | 进片口径 |
| --- | --- | --- |
| 效率 | 在总输出长度与前代相近的情况下，新模型借助并行工具调用显著减少等待工具返回的次数与时间，大幅缩短端到端任务耗时 | 可作脚注；不写具体秒数 |
| 自动电脑操作 | 借助 Agent 框架，用户只需授予相应权限并给出明确指令，模型即可在后台操作电脑、读取屏幕信息并完成一系列操作，达成任务目标 | 必须带「授予权限」「借助 Agent 框架」 |
| CUA 支持 | 可在 DeepSeek Harness、Codex、Claude Code、OpenCode 等框架中调用，并适配 DSH CUA、Trycua、Codex CUA 等 Computer Use 后端组合 | 不写成「接管你的电脑」 |
| 项目构建 | 以较少的提示和素材参考从零构建完整项目的能力持续提升，包括 3D 建模与视频动态场景重建 | 可作「换赛道」判断的证据 |
| 自我改进 | 模型自我训练所需的算子编写、基础设施与框架设计等能力也得到增强 | 只作为官方描述，不展开未给出的数据 |

## 本片不写的话

1. 不写「训练成本减半 / 省了一半算力」：官方没有给成本与份额。
2. 不写「各占一半 / 完全国产 / 彻底绕开英伟达」：官方只说联合训练。
3. 不写「API 全线免费 / 全线降价」：官方只说调用方式与价格保持不变。
4. 不写「提升 X%」：官方没有给 1017 同口径分数。
5. 不把 Terminal-Bench 4.0（1017 口径）和 Terminal Bench 4.1（1214 口径）直接相减。
6. 不写「所有任务全自动」：Computer Use 需要授权、Agent 框架和明确指令。
7. 不把「官方说」改成「实测证明」：本片没有做独立测试。
