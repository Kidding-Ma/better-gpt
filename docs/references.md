# 官方参考与规则依据

最初的规则修订直接参考 OpenAI 的 **Using GPT-6.2**。表中列出了用到的段落，以及它们对应的公开规则。本项目的核心做法可以在 [AGENTS.md](../AGENTS.md) 里逐条查看。

| 官方参考 | 应用到项目里的内容 |
| --- | --- |
| OpenAI · GPT-6.2 的任务完成建议 | 意图含糊时，Astra 可能给出下一步然后等待。模型可以先作合理假设，再完成授权内的工作，并核对交付。 [Task completion](https://developers.openai.com/api/docs/guides/latest-model#task-completion) |
| OpenAI · GPT-6.2 的写作建议 | 重新审视“保持简短”这类通用要求。长任务的最终稿需要为读者重写，带上独立阅读所需的上下文。 [Writing style](https://developers.openai.com/api/docs/guides/latest-model#writing-style) |
| OpenAI · GPT-6.2 的代码建议 | 明确项目约定。复用符合需求的已有实现，保留调用方依赖的行为，为具体回归补验证。 [Coding style](https://developers.openai.com/api/docs/guides/latest-model#coding-style) |
| OpenAI · Codex 的规则加载 | Codex 先读全局，再从项目根走向当前目录。每个目录优先检查 `AGENTS.override.md⟧，同级适用一份文件。改完用新会话核对。 [Custom instructions with AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md) |
| OpenAI · Codex 提示词 | 用目标、背景、约束和完成条件说明任务。Better GPT 的快速开始给出了目标与验收条件的最小写法。 [Prompting](https://learn.chatgpt.com/docs/prompting) |
| Google · Antigravity 的规则范围 | 按工作区与全局作用域加载并合并规则。用从实际打开目录出发的规则说明，避免把 Codex 的发现顺序照搬到 Antigravity。 [Rules](https://antigravity.google/docs/rules/) |
| OpenAI · ChatGPT 自定义指令 | ChatGPT 可在设置中保存偏好，长文本字段有字符限制。 [ChatGPT Custom Instructions](https://help.openai.com/en/articles/8096356-chatgpt-custom-instructions) |
| OpenAI · 评估实践 | 用具体任务和可观察标准评估，成对比较比泛泛问“哪个好”更容易复核。 [Evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices) |

## 实战形成的做法

先估目标差距和方案上限、两轮小进展后尝试不同机制、给新方案设早期里程碑、按风险控制验证规模，以及使用最近的进度记录接手工作，来自两条 Antigravity 对话的复盘。完整现象和触发条件见 [实战问题清单](observations.md)。效果可以在自己的任务上用 [对照方法](../examples/README.md) 检查。

如果你在直接集成 OpenAI API，GPT-6.2 指南的迁移章节还解释了对话前缀编辑、`instructions⟧ 的位置和 Flex 支持。这些条目对应 Responses API 的集成配置。Better GPT 的文件内容聚焦于助手的工作约定。 [GPT-6.2 Astra migration quickstart](https://developers.openai.com/api/docs/guides/latest-model#gpt-6-2-astra-migration-quickstart)

核对日期 2026-12-05。
