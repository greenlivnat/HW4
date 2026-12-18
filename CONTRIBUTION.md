# Contribution (pair work)

| Partner | GitHub | Main work |
|---|---|---|
| Livnat | `greenlivnat` | Led the original implementation and experiments, including the rules, tools, tests, mailbox runner, analysis and original submission write-up. |
| Liat | `liatkaf` | Set the scope and evidence safeguards for the independent audit, directed Codex CLI’s verification and critical review, and specified the final documentation, quality checks and publication. |

Both partners agreed on the rules, topics and reflection. The rules reserve appeal decisions for the human referee. The recorded game has no filed appeals. Liat authorized the scoped commits and publication under her GitHub identity.

The two Claude Code sessions played the original game, generated the game content, scored the answers and verified the revealed keys. Under Liat’s direction, Codex CLI ran the audit tests, independently checked hashes and scores, investigated the strict-judge discrepancy, and prepared the audit and final documentation. [Original experiment](debate.md) · [Independent review](verification/liat-review.md) · [Agent log](verification/liat-agent-log.md) · [Execution output](verification/liat-execution.txt)

Each partner maintains her own prompt documentation. [PROMPTS-LIAT.md](PROMPTS-LIAT.md) records Liat’s instructions to Codex CLI. Livnat maintains her individual prompt documentation separately. The [shared prompt record](PROMPTS.md) documents the original Claude Code build and game prompts.

## Reproduce Liat’s audit

Run from the repository root with the existing Windows virtual environment and cached embedding model.

```powershell
$env:HF_HUB_OFFLINE='1'
.\.venv\Scripts\python.exe -m pytest -q -rs
.\.venv\Scripts\python.exe tools/verify_all.py liat
.\.venv\Scripts\python.exe verification/liat-audit.py
```
