# Contribution (pair work)

| Partner | GitHub | Main work |
|---|---|---|
| Partner 1 | `greenlivnat` | Rules, tools, tests, the postman, running the 6-turn game with Claude Code, analysis, `debate.md`, README |
| Partner 2 | `liatkaf` | Independent audit of all 6 turns on her own computer (`verification/liat.md`): hash order, hash match, re-scoring. Review of `RULES.md` and `debate.md` |

Both partners agreed on the rules, the topics and the reflection.
The commit history shows both accounts: partner 1 built and ran the game, and partner 2 pushed her audit from her own clone.

## How partner 2 reproduces the audit

```bash
git clone https://github.com/greenlivnat/HW4.git && cd HW4
pip install -r requirements.txt
python tools/verify_all.py liat
git add verification/liat.md && git commit -m "Independent audit of all 6 turns (liat)" && git push
```
