![Better GPT · From prompt to verified work](../assets/hero.png)

This is the public version of the global `AGENTS.md` I use today. Copy the whole file or take the section that addresses the problem you are seeing.

**[Read the full English rules](AGENTS.en.md)** · [Plain text](https://raw.githubusercontent.com/Kidding-Ma/better-gpt/main/docs/AGENTS.en.md) · [简体中文](../README.md)

## Find the rule you need

| What the assistant does | What the rule asks for |
| --- | --- |
| Copies a reference but leaves your actual problem unsolved | Identify the outcome you need and use it to decide what to change. [First principles](AGENTS.en.md#first-principles) |
| Keeps tweaking parameters while the target stays out of reach | Estimate the gap and the ceiling of the current approach, then run a small experiment to locate the cause. [Solve difficult problems](AGENTS.en.md#solve-difficult-problems) |
| Says it verified the work, but the normal entry point fails | Check the result through its normal entry point and report the actual checks and outcomes. [Check before delivery](AGENTS.en.md#check-before-delivery) |
| Repeats old experiments when a new chat takes over | Read the project's progress record and resume from the current best result and the approaches already ruled out. [Resume long tasks across chats](AGENTS.en.md#resume-long-tasks-across-chats) |

## Use it

- **Try it once.** Paste the rules above your next task. For ordinary ChatGPT you can also use the short custom instructions. [ChatGPT version](chatgpt.md#english)
- **Use it for one project.** Save the English rules as `AGENTS.md` in the project root. If the project has one already, merge in the sections you need and keep the project's commands and acceptance criteria.
- **Set it as a Codex default.** Merge it into `~/.codex/AGENTS.md` or into `AGENTS.md` in your custom `CODEX_HOME`. A non-empty `AGENTS.override.md` takes precedence in the same directory. Start a new session from the project directory and confirm which files loaded. [Codex instruction discovery](https://learn.chatgpt.com/docs/agent-configuration/agents-md)

## Try a real repair

Copy the example's `fix` directory into your workspace, add the rules, and give the assistant this task. [Python exercise and checks](../examples/README.md#english)

```text
Fix the crash in report.py when the input has no successful runs.
Running python report.py failed-only.json should print {"successful_runs": 0, "average_seconds": null}.
Also run python -m unittest -v and report the results of both checks.
```

Check which files changed, whether you can reproduce the two results, and how often you had to intervene. To try it on your own work, run the same task with the same model and starting files, adding Better GPT to one run. [More examples and comparison instructions](../examples/README.md#english)

[Field notes in Chinese](observations.md) · [References](references.md) · [Share a reproducible case](../CONTRIBUTING.md) · [MIT license](../LICENSE)
