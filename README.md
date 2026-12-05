![Better GPT · From prompt to verified work](assets/hero.png)

[![GitHub Stars](https://img.shields.io/github/stars/Kidding-Ma/better-gpt?style=flat&label=Stars&logo=github&color=9a6700)](https://github.com/Kidding-Ma/better-gpt/stargazers)
[![GitHub Release](https://img.shields.io/github/v/release/Kidding-Ma/better-gpt?label=Release&display_name=tag&color=0969da)](https://github.com/Kidding-Ma/better-gpt/releases/latest)
[![Docs and examples](https://github.com/Kidding-Ma/better-gpt/actions/workflows/checks.yml/badge.svg?branch=main&event=push)](https://github.com/Kidding-Ma/better-gpt/actions/workflows/checks.yml)
[![MIT License](https://img.shields.io/badge/License-MIT-2da44e)](LICENSE)

**给 GPT 一句目标，让它自己找背景、把事做完、交付可核对的结果。**

这里是我当前使用的全局 `AGENTS.md` 的公开版，源于 Astra 和 Sol 在实际任务中的复盘。文件里的规则可以直接复制，也可以按问题取用。

**[阅读当前 AGENTS.md](AGENTS.md)** · [复制纯文本](https://raw.githubusercontent.com/Kidding-Ma/better-gpt/main/AGENTS.md) · [实战复盘](docs/observations.md) · [English](docs/README.en.md)

## 一句话开始

在能读取链接的助手里，把下面这段发给它并填上目标和验收结果。如果当前工具无法打开链接，直接把规则正文贴在任务前面。

```text
请读取这份 AGENTS.md，并在这次任务中按它工作。
https://raw.githubusercontent.com/Kidding-Ma/better-gpt/main/AGENTS.md
把【任务目标】做到【我能核对的验收结果】。
```

## 遇到这些问题时

| 你遇到的问题 | 给助手的工作方式 |
| --- | --- |
| 照着参考改完了，实际需求还没解决 | 用你验收时会看什么来定义成功。 [目标](AGENTS.md#目标) |
| 反复调参，离目标还是很远 | 先算差距和方案上限，收益太小时试另一种机制。 [按收益分配精力](AGENTS.md#三个工作方式) |
| 说“已验证”，实际入口一跑就失败 | 交付截图、线上结果或真实输出，已有功能给出改前改后对比。 [用证据交付](AGENTS.md#三个工作方式) |
| 换个对话接手，又从头试一遍 | 沿用项目的进度记录，从当前最好结果和已经排除的方向继续。 [跨多轮对话的长任务](AGENTS.md#跨多轮对话的长任务) |

想直接套用到手头的任务，可以从**接手卡住的项目**或**验收已有产物的改动**开始。 [可复制的任务示例](docs/observations.md#把复盘用到自己的任务)

## 怎么用

| 使用场景 | 配置位置 |
| --- | --- |
| Codex 或 Antigravity 的一个项目 | 放到项目根目录的 `AGENTS.md`。已有文件时合入需要的段落，保留项目的硬约束和运行命令。 |
| Codex 全局 | 合入 `~/.codex/AGENTS.md`，设置过 `CODEX_HOME` 则用该目录。非空的同级 `AGENTS.override.md` 会优先加载。 [Codex 规则加载](https://learn.chatgpt.com/docs/agent-configuration/agents-md) |
| Antigravity 全局 | 合入 `~/.gemini/config/AGENTS.md`。Antigravity 会合并工作区和全局规则。 [Antigravity 规则加载](https://antigravity.google/docs/rules/) |
| ChatGPT | 把规则贴在当前任务前，也可以保存到自定义指令。 [ChatGPT 短版](docs/chatgpt.md) |

配置文件后，可以从你实际工作的项目目录开一个新会话，让助手列出加载的规则文件。项目里有嵌套仓库时，先确认打开的是哪个仓库。

## 跑一个实际例子

把示例的 `fix` 目录复制到工作区，按上面的方式加上规则，然后把这段任务发给助手。 [Python 修复题和验收步骤](examples/README.md#任务-1--修好空结果)

```text
修好 report.py 在没有成功记录时的崩溃。
运行 python report.py failed-only.json 应输出 {"successful_runs": 0, "average_seconds": null}。
也请运行 python -m unittest -v，并交付两项检查的实际结果。
```

保留原版跑一次，再对照改后的输出。记录两项检查是否通过，以及你中间催了几次。 [更多例子和对照方法](examples/README.md)

[官方参考](docs/references.md) · [分享一次对照结果](CONTRIBUTING.md)
