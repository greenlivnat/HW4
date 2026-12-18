# Contribution (pair work)

| Partner | GitHub | Main work |
|---|---|---|
| Livnat | `greenlivnat` | Led the original implementation and experiments, including the rules, tools, tests, mailbox runner, analysis and original submission write-up. |
| Liat | `liatkaf` | Set the audit scope and evidence safeguards, directed the independent verification and technical corrections, and specified the regression tests, final documentation and publication. |

Both partners agreed on the rules, topics and reflection. The rules reserve appeal decisions for the human referee. The recorded game has no filed appeals. Liat authorized the scoped commits and publication under her GitHub identity.

The two Claude Code sessions played the original game, generated the game content, scored the answers and verified the revealed keys. Under Liat’s direction, Codex CLI ran the audit tests, independently checked hashes and scores, investigated the strict-judge discrepancy, and prepared the audit and final documentation. [Original experiment](debate.md) · [Independent review](verification/liat-review.md) · [Agent log](verification/liat-agent-log.md) · [Execution output](verification/liat-execution.txt)

[PROMPTS-LIAT.md](PROMPTS-LIAT.md) records Liat’s actual instructions to Codex CLI. Livnat documented the original Claude Code build and game prompts in the [shared prompt record](PROMPTS.md).

For the final pass, Liat relayed the lecturer’s tie-break rule and directed Codex to implement the mismatch award, resolve numerical near-ties and write regressions while preserving the original run. Codex edited the tools and tests, verified the archive again and captured the resulting test output. [LIAT-03](PROMPTS-LIAT.md#liat-03--final-quality-improvement-and-agent-supervision) · [Technical commit](https://github.com/greenlivnat/HW4/commit/31560a2) · [Final execution](verification/liat-final-execution.txt)

Liat then set the Reliability Lab’s scope, the requirement to freeze expectations before measurement, and the clean-environment acceptance checks. Codex constructed the labeled fixtures, reused the existing judges, produced the comparison and ran the separate-environment verification. Livnat’s original game and prompt record were preserved. [LIAT-04](PROMPTS-LIAT.md#liat-04--innovation-reproducibility-and-final-enhancement) · [Lab report](judge-lab/README.md) · [Lab commit](https://github.com/greenlivnat/HW4/commit/f74818d)

## Reproduce Liat’s audit

Run from the repository root with the existing Windows virtual environment and cached embedding model.

```powershell
$env:HF_HUB_OFFLINE='1'
.\.venv\Scripts\python.exe -m pytest -q -rs
.\.venv\Scripts\python.exe tools/verify_all.py liat
.\.venv\Scripts\python.exe verification/liat-audit.py
```
