![Better GPT · From prompt to verified work](assets/hero.png)

这是我现在使用的全局 `AGENTS.md` 的公开版。可以直接复制全文，也可以把与你遇到的问题相关的一段合进已有规则。

**[阅读完整 AGENTS.md](AGENTS.md)** · [纯文本](https://raw.githubusercontent.com/Kidding-Ma/better-gpt/main/AGENTS.md) · [English](docs/README.en.md)

## 遇到这些问题时

| 你遇到的问题 | 规则要求助手怎么做 |
| --- | --- |
| 照着参考改完了，实际需求还没解决 | 先确认你要拿到的结果，再用这个目标判断哪里需要改。 [根本原则](AGENTS.md#根本原则) |
| 反复调参，离目标还是很远 | 先算差距和现有方案的上限，再做一个能定位原因的小实验。 [解决难题](AGENTS.md#解决难题) |
| 说“已验证”，实际入口一跑就失败 | 交付前按你真正会用的方式检查，写清实际跑了什么和结果如何。 [交付前检查](AGENTS.md#交付前检查) |
| 换个对话接手，又从头试一遍 | 沿用项目的进度记录，从当前最好结果和已经排除的方向继续。 [跨多轮对话的长任务](AGENTS.md#跨多轮对话的长任务) |

## 怎么用

- **先试一次。** 把规则正文粘贴到这次任务前。在普通 ChatGPT 里也可以使用短版自定义指令。 [ChatGPT 短版](docs/chatgpt.md)
- **用于一个项目。** 把规则保存为项目根目录的 `AGENTS.md`。已有文件时，把需要的段落合进去，保留项目的运行命令和验收要求。
- **设为 Codex 的全局默认规则。** 合入 `~/.codex/AGENTS.md`，设置过 `CODEX_HOME` 则用该目录。非空的同级 `AGENTS.override.md` 会优先加载。改完从项目目录开一个新会话确认规则来源。 [Codex 的规则加载说明](https://learn.chatgpt.com/docs/agent-configuration/agents-md)

## 跑一个实际例子

把示例的 `fix` 目录复制到工作区，按上面的方式加上规则，然后把这段任务发给助手。 [Python 修复题和验收步骤](examples/README.md#任务-1--修好空结果)

```text
修好 report.py 在没有成功记录时的崩溃。
运行 python report.py failed-only.json 应输出 {"successful_runs": 0, "average_seconds": null}。
也请运行 python -m unittest -v，并交付两项检查的实际结果。
```

交付时看看它改了哪些文件、两项结果能否复现、你催了几次。也可以固定任务、模型和起始文件，对照加入这份规则前后的验收结果。 [更多例子和对照方法](examples/README.md)

[实战问题复盘](docs/observations.md) · [参考资料](docs/references.md) · [分享你遇到的问题](CONTRIBUTING.md) · [MIT 许可](LICENSE)
