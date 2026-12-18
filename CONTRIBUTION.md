# Contribution (pair work)

| Partner | GitHub | Main work |
|---|---|---|
| Livnat | `greenlivnat` | Rules, tools, tests, mailbox runner, original six-turn game with Claude Code, analysis, debate and README. |
| Liat | `liatkaf` | Directed Codex to independently audit all six recorded turns. Codex ran the tests, verified delivery order and hashes, recalculated scores and metrics, repeated the judge experiment, and documented findings and limitations. |

Both partners agreed on the rules, topics and reflection. See the [regenerated verification](verification/liat.md), [independent review](verification/liat-review.md), [agent log](verification/liat-agent-log.md) and [captured command output](verification/liat-execution.txt).

## Reproduce Liat’s audit

Run from the repository root with the existing Windows virtual environment and cached embedding model.

```powershell
$env:HF_HUB_OFFLINE='1'
.\.venv\Scripts\python.exe -m pytest -q -rs
.\.venv\Scripts\python.exe tools/verify_all.py liat
.\.venv\Scripts\python.exe verification/liat-audit.py
```
