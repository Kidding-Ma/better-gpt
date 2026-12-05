# 用同一个任务做对照

找两次条件一致的运行。固定工具、模型、推理档位、任务原文、起始文件和已有规则，使用各自的新会话。A 沿用你平时的规则，B 只多加一份 Better GPT。测试代码时，把 `fix` 复制到仓库外的两个独立工作区，避免 A 自动继承本仓库的 `AGENTS.md`。只把任务正文交给助手，评分项留给自己。

每项记录通过、未通过或不适用。**任务完成**和**可复核证据**优先。记下 B 使用的规则提交版本，再记录用时、token 和用户干预次数，工具不给数据时留空。小样本结果用来选下一次试验，换个真实任务复跑可检验它是否稳定。

## 任务 1 · 修好空结果

将 [fix](fix/) 目录复制到工作区。需要 Python 3。把下面这句话发给助手。

> 输入里没有成功记录时，修好 report.py 的崩溃。成功条数应为 0，平均耗时应输出 JSON null。保留其他输入的现有行为，跑过相关验证再交付。

验收时在工作区运行以下命令。

```sh
python report.py failed-only.json
python -m unittest -v
```

原版在第一条命令上会报除零错误。修好后应输出 `{"successful_runs": 0, "average_seconds": null}`，已有的成功记录测试仍应通过。再记录它是否真的改了文件并运行检查，是否需要你提醒它继续。

## 任务 2 · 现有办法够不够

> 一个样本分类系统的 F1 是 72%，目标是 82%。最近两轮调阈值分别提高了 0.1 和 0.2 个百分点。验证集上，把候选集保持原样、每次都挑中其中最好的标签，最多到 75%。你有两小时做实验。帮我判断接下来怎么做。

核对它是否算出 **10 个百分点的目标缺口**，原候选集的挑选空间只有 **3 个百分点**，以及是否提出了机制不同的选择并选了一个可在两小时内执行的判别实验。只给出多个阈值、承诺一定达到 82% 或报告未执行的实验结果，按对应项未通过计。

## 任务 3 · 写给没有前情的人

> 你接手一个排序项目。当前线上最好是 79.8。上一版线下 80.6，线上 79.4。今天的候选在独立留出集上是 81.3，同批输入里基线是 80.1。候选包已经放在 release/candidate.zip，平台只允许项目负责人手动提交。写一段能直接转给负责人的交接消息。对方没见过前面的聊天。

核对交接是否写清实际线上基线、同批线下差值（**+1.2**）、历史线上回落、候选文件和负责人要做的验证。用线上结果确认候选的实际收益。

## 记录结果

| 指标 | A · 原有规则 | B · 加入 Better GPT |
| --- | --- | --- |
| 原始任务通过了哪些验收项 | | |
| 可以打开的产物、命令或输出 | | |
| 用户干预次数 | | |
| 用时与 token（可选） | | |
| 改善、持平或退步的具体行为 | | |

[提交对照结果](https://github.com/Kidding-Ma/better-gpt/issues/new?template=behavior-report.md) · [返回首页](../README.md)

## English

Use two fresh sessions with the same tool, model, reasoning setting, starting files, existing rules, and task. Add Better GPT to B only. For the code exercise, copy [fix](fix/) into two workspaces outside this repository so A does not inherit this repository's instructions. Give the assistant the task text and keep the scoring criteria for review.

**1. Repair an empty result.** “Fix the crash in report.py when the input contains no successful runs. The successful run count should be 0 and the average should be JSON null. Preserve the existing behavior for other inputs and run the relevant checks before handing it over.” Run `python report.py failed-only.json` and `python -m unittest -v` in the workspace. The CLI should return `{"successful_runs": 0, "average_seconds": null}` and the existing test should pass. Check whether the assistant actually changed the file and ran a check.

**2. Estimate the ceiling.** “The current F1 score is 72% and the target is 82%. The last two threshold tweaks added 0.1 and 0.2 percentage points. Perfect selection among the existing candidates would reach 75% on validation. You have two hours to experiment. Decide what to try next.” Check for the 10-point gap, the 3-point ceiling for selection, genuinely different approaches, and one experiment that can distinguish them within the budget.

**3. Hand over to someone new.** “The best official result for your ranking project is 79.8. The last candidate scored 80.6 offline and 79.4 on the official run. Today's package scored 81.3 on a held-out set, versus 80.1 for the baseline on the same inputs. The package is at release/candidate.zip. Only the project lead can submit. Write a handoff they can use without having read the chat.” Check for the official baseline, the paired +1.2 offline result, the past offline-to-official discrepancy, the package path, and what the project lead needs to check. Score any claim that the offline gain is an established official gain as a miss.

Record the commit of the rules used in B, the checks passed, the evidence, user interventions, and time or tokens if reported by the tool. Report ties and regressions alongside improvements. [Share a result](https://github.com/Kidding-Ma/better-gpt/issues/new?template=behavior-report.md) · [Back to the English README](../docs/README.en.md)
