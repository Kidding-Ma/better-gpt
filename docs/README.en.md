![Better GPT · From prompt to verified work](../assets/hero.png)

[![GitHub Stars](https://img.shields.io/github/stars/Kidding-Ma/better-gpt?style=flat&label=Stars&logo=github&color=9a6700)](https://github.com/Kidding-Ma/better-gpt/stargazers)
[![GitHub Release](https://img.shields.io/github/v/release/Kidding-Ma/better-gpt?label=Release&display_name=tag&color=0969da)](https://github.com/Kidding-Ma/better-gpt/releases/latest)
[![Docs and examples](https://github.com/Kidding-Ma/better-gpt/actions/workflows/checks.yml/badge.svg?branch=main&event=push)](https://github.com/Kidding-Ma/better-gpt/actions/workflows/checks.yml)
[![MIT License](https://img.shields.io/badge/License-MIT-2da44e)](../LICENSE)

**Give GPT a goal and let it find the context, finish the work, and show the result.**

This is the public version of my current global `AGENTS.md`, shaped by using Astra and Sol on real tasks. Copy the whole file or use the section that addresses the problem you are seeing.

**[Read the current English rules](AGENTS.en.md)** · [Copy plain text](https://raw.githubusercontent.com/Kidding-Ma/better-gpt/main/docs/AGENTS.en.md) · [Field notes in Chinese](observations.md) · [简体中文](../README.md)

## Start with one sentence

Fill in your goal and how you will check it. If your assistant cannot open the link, paste the rules above the task.

```text
Read this AGENTS.md and use it as the working agreement for this task.
https://raw.githubusercontent.com/Kidding-Ma/better-gpt/main/docs/AGENTS.en.md
Complete [goal]. I will check it by [observable result].
```

## Find the rule you need

| What the assistant does | What the rule asks for |
| --- | --- |
| Copies a reference and leaves your problem unsolved | Define success using the outcome you will check. [Goal](AGENTS.en.md#goal) |
| Keeps tweaking parameters while the target stays out of reach | Estimate the gap and the ceiling of the current approach. Try a different mechanism if the upside is too small. [Spend effort where it matters](AGENTS.en.md#three-ways-to-work) |
| Says it verified the work, but the normal entry point fails | Share an actual screenshot, live result, or command output, with a before-and-after comparison when applicable. [Show evidence](AGENTS.en.md#three-ways-to-work) |
| Repeats old experiments when a new chat takes over | Read the project's progress record and resume from the current best result and the approaches already ruled out. [Resume long tasks across chats](AGENTS.en.md#resume-long-tasks-across-chats) |

## Use it

| Where to use it | Where to put it |
| --- | --- |
| One project in Codex or Antigravity | Save it as `AGENTS.md` in the project root. If one exists, merge the sections you need and keep project constraints and commands. |
| Codex globally | Merge it into `~/.codex/AGENTS.md` or use your configured `CODEX_HOME`. A non-empty `AGENTS.override.md` takes precedence in the same directory. [Codex instruction discovery](https://learn.chatgpt.com/docs/agent-configuration/agents-md) |
| Antigravity globally | Merge it into `~/.gemini/config/AGENTS.md`. Antigravity merges workspace and global rules. [Antigravity rules](https://antigravity.google/docs/rules/) |
| ChatGPT | Paste the rules above a task or save the short version as custom instructions. [Short version](chatgpt.md#english) |

After installing the file, start a new session from the project directory and ask the assistant which instruction files it loaded. With nested repositories, check which repository you opened.

## Try a real repair

Copy the example's `fix` directory into your workspace, add the rules, and give the assistant this task. [Python exercise and checks](../examples/README.md#english)

```text
Fix the crash in report.py when the input has no successful runs.
Running python report.py failed-only.json should print {"successful_runs": 0, "average_seconds": null}.
Also run python -m unittest -v and report the results of both checks.
```

Run the original once and compare the result with the fixed version. Record which checks passed and how often you had to intervene. [More examples and comparison instructions](../examples/README.md#english)

[Official references](references.md) · [Share a reproducible comparison](../CONTRIBUTING.md)
