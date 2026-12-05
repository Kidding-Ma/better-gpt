![Better GPT · From prompt to verified work](assets/hero.png)

**一句话交代目标，让 GPT 自己补齐背景、选方向、做完并验证。** Better GPT 是一份可复制的 `AGENTS.md⟧，针对 GPT-6.2 Astra 和 Sol 在真实项目里暴露出的毛病。它用几条工作规则把“继续修”“把它做完”变成有证据的交付。

**[一句话开始](#一句话开始)** · **[下载规则](https://raw.githubusercontent.com/Kidding-Ma/better-gpt/v1.0.0/AGENTS.md)** · **[实战问题清单](docs/observations.md)** · **[用同一任务对照](examples/README.md)** · **[官方参考](docs/references.md)** · **[English](docs/README.en.md)**

## 一句话开始

在 Codex 或 Antigravity 中打开你的项目，把下面整段发给助手，再填上目标。用不了链接时，可直接复制 [规则正文](AGENTS.md) 到任务前面。

```text
请读取这份 AGENTS.md，并在本次任务中按它工作。
https://raw.githubusercontent.com/Kidding-Ma/better-gpt/v1.0.0/AGENTS.md
我的目标是【填入任务】。看到【具体结果或验收条件】就算完成。
```

试一句具体的，例如“修好空输入时报错的问题，跑受影响的测试再交付”。助手可以从项目里找入口和复现方式。只有你知道的轻重缓急、外部结果和硬限制，直接补在任务里。

| 想在哪儿用 | 怎么设置 |
| --- | --- |
| 当前对话 | 用上面的提示词，或粘贴规则正文。 |
| 一个项目 | 在项目根目录放 `AGENTS.md⟧。如果已存在项目规则，把需要的段落合进去，保留项目约束、运行命令和验收方式。 [Antigravity 的规则范围](https://antigravity.google/docs/rules/) |
| Codex 的所有项目 | 合入 `${CODEX_HOME}/AGENTS.md⟧，默认是 `~/.codex/AGENTS.md⟧。检查同级 `AGENTS.override.md⟧，然后从项目目录开启新会话确认规则来源。 [加载规则](https://learn.chatgpt.com/docs/agent-configuration/agents-md) |
| 普通 ChatGPT | 复制 [自定义指令短版](docs/chatgpt.md)，也可以只贴到当前聊天。文件操作和验证取决于该聊天的工具。 |

## 为什么做这个项目

我们在两次 Antigravity 对话里复盘了 Astra 和 Sol 的真实使用问题。最典型的一次，GPT 围绕已有方案反复调参、改挑选策略。回头一算，即使能完美挑中现有候选，理论增益也够不到目标。另一次，Sol 给 Astra 写的交接提示把本该探索的新方向又限定在旧架构里。

| 你看到的行为 | 给助手的改法 |
| --- | --- |
| “我可以接着做，你要我继续吗？” | 在授权范围内继续，细节可撤回就自行判断。 |
| 改了几轮参数，离目标仍然很远 | 先算缺口和上限，用一个小实验判断该换哪一层。 |
| 一点线下收益要验很多遍，有苗头的候选迟迟不给试 | 按风险选验证范围，用可复核证据交付候选，保留项目要求的正式验收。 |
| 追着说明和日志读，消耗很多 token，结果几乎没动 | 从当前进度和最可能改变决策的证据开始。 |
| 汇报和交接提示满是缩写，代码越改越防御 | 面向读者重写交接，复用已有实现，确认新增分支处理了真实需求。 |

[完整的问题、触发条件和改法](docs/observations.md)

## 用自己的任务试一次

选一个它最近卡过的任务。用相同模型、推理强度、项目快照和任务描述跑两次，其中一轮加上 Better GPT。看**任务做完了吗、哪项证据能复核、需要你催几次**。仓库附有一个可运行的 Python 修复题，以及改进方向选择和项目交接两道对照题。

**[打开对照题和评分表](examples/README.md)** · **[提交一次对照记录](https://github.com/Kidding-Ma/better-gpt/issues/new?template=behavior-report.md)**

## 官方参考

OpenAI 的 GPT-6.2 指南讨论了 Astra 在意图含糊时等待确认、把工作简写带进最终回复等行为，也给出了推进任务和核对交付的提示词示例。Better GPT 把这些建议与实战中遇到的决策、验证和交接问题整理到了一份可复用的文件里。 [OpenAI · Using GPT-6.2](https://developers.openai.com/api/docs/guides/latest-model#prompting-best-practices)

[查看完整来源与规则对照](docs/references.md)

觉得它帮你少催了一次，欢迎点个 **Star**。有可复现的情况，欢迎按 [贡献说明](CONTRIBUTING.md) 分享。项目采用 [MIT 许可](LICENSE)。
