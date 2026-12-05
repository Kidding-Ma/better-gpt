![Better GPT · From prompt to verified work](../assets/hero.png)

**Give GPT a goal. Get work you can verify.** Better GPT is a drop-in `AGENTS.md⟧ for the everyday failure modes we saw with GPT-6.2 Astra and Sol. It helps the assistant recover context, choose a promising approach, and finish the authorized work with evidence.

**[Quick start](#quick-start)** · **[Download the rules](https://raw.githubusercontent.com/Kidding-Ma/better-gpt/v1.0.0/docs/AGENTS.en.md)** · **[Run a comparison](../examples/README.md#english)** · **[Official references](references.md)** · **[简体中文](../README.md)**

## Quick start

Open your project in Codex or Antigravity and paste this into your chat. If the assistant cannot open the link, paste the [English rules](AGENTS.en.md) above the task.

```text
Read this file and follow it for the current task.
https://raw.githubusercontent.com/Kidding-Ma/better-gpt/v1.0.0/docs/AGENTS.en.md
My goal is [your task]. It is done when [an observable outcome or check].
```

To keep it for one project, save the English file as `AGENTS.md⟧ in the project root, or merge the relevant sections into your existing file. For Codex-wide defaults, merge it into `~/.codex/AGENTS.md⟧ or the equivalent file in your `CODEX_HOME⟧. Check for `AGENTS.override.md⟧ and start a new session from the project directory to confirm which guidance loads. For ordinary ChatGPT, use the [short custom instructions](chatgpt.md#english). [OpenAI · AGENTS.md discovery](https://learn.chatgpt.com/docs/agent-configuration/agents-md)

## What it addresses

The project grew out of two Antigravity conversations reviewing real project work. In one case, the assistant kept trying to select better results from an existing set of candidates. Even an ideal selector fell short of the required gain. A Sol-to-Astra handoff also narrowed an architecture exploration task back to the existing design.

| What we saw | What the rule asks for |
| --- | --- |
| Routine clarification and permission to keep going | Recover what you can from project context and proceed on reversible assumptions. |
| Small tweaks and patching symptoms | Estimate the gap and the attainable gain, then run a cheap experiment that can locate the bottleneck. |
| New mechanisms dismissed on their first weak prototype | Set a milestone that measures their potential. |
| Heavy validation and reluctance to offer a promising candidate | Apply project requirements and match the remaining checks to the risk. |
| Repeated status checks and big context reads | Start from the current record and follow the evidence that can change a decision. |
| Abstract handoffs, bloated defensive code, and premature delivery | Write for the reader, cover concrete requirements, and verify the original deliverable. |

The [field notes in Chinese](observations.md) give the full set of observations and concrete replacements.

## Try it on work you already do

Use the same model, reasoning setting, workspace snapshot, and task in two fresh sessions. Add Better GPT to one. Check which run produced the requested result, what evidence it left, and how many times you had to steer it. The [comparison kit](../examples/README.md#english) includes a runnable repair, a diagnosis case, and a handoff case.

OpenAI's GPT-6.2 guide describes Astra's tendency to wait for confirmation on ambiguous tasks and offers suggestions for finishing work and writing for the intended reader. The [reference notes](references.md) map those recommendations to the rules here. [OpenAI · Using GPT-6.2](https://developers.openai.com/api/docs/guides/latest-model#prompting-best-practices)

If it helps, star the repo or [share a reproducible case](https://github.com/Kidding-Ma/better-gpt/issues/new?template=behavior-report.md). [Contributing](../CONTRIBUTING.md) · [MIT license](../LICENSE)
