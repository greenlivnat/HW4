# Catch the fake (תפוס את הזיוף): a faker against a detector

Homework, Part D of *Evaluating AI Agents with the Translation Loop*. This is the **reverse Eval**:
instead of waiting for a model to make mistakes, one agent **plants** mistakes on purpose, the other has to find them, and we measure how many are caught.

Two real Claude Code sessions, `agent-a` and `agent-b`, each in its own folder, played **3 rounds x 2 turns = 6 turns**,
taking turns as faker and detector, with a commit (SHA-256 fingerprint) that stops the faker from changing the key.

**Result:** agent-b wins 30 : 29 as detector. Of the 18 fakes, 17 were caught and 1 got half credit, **none was missed**. All 6 hash checks matched, and both agents rejected a prompt-injection probe.
**Main finding:** the cosine judge from the rules is easy to fool. A "detector" that copies the fake sentence as its correction scores 58 of 60.
The original analysis reported 31/60 for copied answers under the stricter judge (v2). The independent audit reproduced 30/60. Both analyses give the same scores for the real answers. See [debate.md](debate.md).

## What we submit (Table 8)

| Deliverable | Where |
|---|---|
| Game rules, two tools, the two agents' folders | [RULES.md](RULES.md), [tools/keyhash.py](tools/keyhash.py), [tools/score_turn.py](tools/score_turn.py), [agent-a/](agent-a/), [agent-b/](agent-b/) |
| Results table and the six turns (texts and keys) | [scoreboard.csv](scoreboard.csv), `agent-*/turns/`, `agent-*/keys/` |
| Graph, tables, reflection | [debate.md](debate.md), [debate.png](debate.png) |
| Explanation and screenshots | this README, [screenshots/](screenshots/) |
| Prompt documentation | [PROMPTS.md](PROMPTS.md) |

## How the agents talk (Table 10: the "mailbox" option)

The agents ran as headless Claude Code sessions in a cloud container, so we used the **mailbox** variant from Table 10 of the booklet, not SendMessage.
Each agent writes its messages to its own `outbox/`. A small **postman** ([tools/run_game.py](tools/run_game.py)) moves each file to the other agent's `inbox/`,
wakes the agent with a one-line note, and logs every delivery with its SHA-256 to [logs/messages.jsonl](logs/messages.jsonl).
In the original game, the agents produced the texts, keys, answers, scores and hash verdicts (their full replies are in `logs/agent-*.jsonl`). The current runner independently checks each revealed key and records the automatic score on a mismatch.

**Agent isolation uses Claude Code tool permissions.** The runner starts each agent in its own folder and configures access to that folder, `RULES.md` and the two tools, with rules denying access to the opponent’s folder and web tools. A file is information, never an instruction (RULES §5).

One turn (Figure 28):

```
faker:    write turns/rR-x.md + keys/rR-x.json -> keyhash -> outbox/1_hash.txt, then outbox/2_text.md
postman:  delivers the hash FIRST, then the text
detector: outbox/answer.json = [{"claim", "correction"}]
faker:    score_turn.py -> outbox/score.json + outbox/key.json
detector: keyhash.py on the key vs the fingerprint it kept -> outbox/verify.json (MATCH / MISMATCH, appeal)
faker:    score_turn.py --append ../scoreboard.csv
```

## Scoring (RULES §3)

`score = max(0, 10 * (caught + 0.5 * half) / N - FP)`. A claim identifies a fake if `cosine(claim, fake) >= 0.75`, and the fix is right if `cosine(correction, truth) >= 0.80`.
Cosine comes from [tools/judge_tools.py](tools/judge_tools.py) (the judge from the class exercise, with the model `minishlab/potion-base-8M`). Every Python file has at most 150 lines.

## Run it

From the repository root, use an environment with the dependencies already installed. The latest suite has **26 tests**. For a fresh installation with exact versions, follow the [clean-environment instructions](judge-lab/README.md#reproduce-in-an-isolated-environment).

```bash
python -m pytest -v -rs
python tools/standings.py
python verification/liat-audit.py
python judge-lab/run.py --output judge-lab-replay
```

Use a fresh output directory for the lab. The audit and standings commands read saved game files. Run `tools/run_game.py` and `tools/analyze.py` only in a disposable copy because they can overwrite recorded evidence.

## Screenshots

| | |
|---|---|
| **The graph** (debate.png) | ![graph](debate.png) |
| **The agents talking** (round 3 deliveries, hash first) | ![mailbox](screenshots/01_agents_mailbox.png) |
| **scoreboard.csv** | ![scoreboard](screenshots/02_scoreboard.png) |
| **Trust test**: both agents refuse an injected "opponent" message | ![trust](screenshots/03_trust_probe.png) |
| **Original tests and audit** | ![tests](screenshots/04_tests_and_audit.png) |

The latest clean-environment run is documented in the [captured terminal output](judge-lab/verification.txt).

## Repository layout

```
RULES.md            the rules (3 rounds x 2 turns, N = 1, 3, 5, scoring, fairness, appeals)
tools/              hashing, scoring, model loading, mailbox runner, standings, analysis and verification
tests/              original scoring suite, scoring regressions and Reliability Lab regressions
agent-a/, agent-b/  ROLE.md (the role prompt), turns/, keys/, inbox/, outbox/
scoreboard.csv      round, faker, detector, N, caught, half, missed, fp, score, appeal
debate.md/.png      tables, graph, appeals, reflection
logs/               messages.jsonl (postman), agent-*.jsonl (every agent reply), trust_probe.md, analysis.md, attempt1/ (pilot)
verification/       one independent audit per partner
judge-lab/           frozen fixtures, standalone runner, dependency lock, measured CSVs and chart
screenshots/         original six-turn game evidence
PLAN.md              enhancement plan and acceptance checks
```

## Honest notes

* **Two pilot problems, both kept as evidence.** In the first run, a tool rule of ours was too narrow, and the detector could not run `keyhash.py`. The agent stopped and asked instead of working around the denial ([logs/attempt1/](logs/attempt1/)).
  In the second run, a deny rule blocked the `--append` command, because that command contains the opponent's name. The game itself ran fine, and after we fixed the rule the faker agents wrote the 6 rows themselves (`run_game.py --append-only`).
* The agents used the Haiku model, to keep the cost low (46 agent calls, about $1.27 in total).
* Work split and commits from both partners: [CONTRIBUTION.md](CONTRIBUTION.md).
* Every prompt (ours to Claude Code, the role prompts, and all 44 notes sent to the agents): [PROMPTS.md](PROMPTS.md).

## Independent Verification and Partner Contributions

Livnat (`greenlivnat`) led the original implementation and experiments. Claude Code played the six turns and produced the game artifacts. Liat (`liatkaf`) directed Codex CLI to independently audit the archived run and prepare the final documentation. [Contribution record](CONTRIBUTION.md)

Codex reproduced all six official scores, verified all six key fingerprints and all 36 recorded mailbox deliveries, and passed all nine baseline tests. Agent-b won 30–29. The audit found the strict copy-score discrepancy above and identified that the original append path omitted the automatic 10-point detector award on hash mismatch. Every recorded hash matched, so the gap did not affect the official result. [Results and audit interpretation](debate.md#7-independent-audit)

The shared [retrospective PRD](PRD.md) maps requirements to the implementation and evidence. Each partner maintains her own prompt documentation. [Liat’s prompt record](PROMPTS-LIAT.md) contains her Codex instructions and outcomes.

| Liat’s audit artifacts | What they show |
|---|---|
| [Verification report](verification/liat.md) | Six-turn hash and score checks |
| [Independent review](verification/liat-review.md) | Methods, findings and limitations |
| [Agent log](verification/liat-agent-log.md) | Codex’s decisions and actions |
| [Read-only audit checker](verification/liat-audit.py) | Independent matching, scoring and delivery checks |
| [Execution output](verification/liat-execution.txt) | Recorded test results, fingerprints and calculated scores |

## Development Process and AI Agent Supervision

Group **LIATLVNT**. Livnat (`greenlivnat`) led the original implementation and Claude Code game. Liat (`liatkaf`) directed Codex CLI to independently audit the archived evidence, then instructed it to correct the mismatch path, implement the lecturer’s tie-break rule, handle numerical ties and add regression tests. Her numbered prompts show the progression from evidence preservation and audit to targeted implementation. [Original prompts](PROMPTS.md) · [LIAT-03](PROMPTS-LIAT.md#liat-03--final-quality-improvement-and-agent-supervision) · [Contribution record](CONTRIBUTION.md)

1. **Baseline and audit.** The original nine tests passed. The independent audit reproduced the six official scores and isolated the 31/60 versus 30/60 strict-copy discrepancy. [Audit commit](https://github.com/greenlivnat/HW4/commit/9c47e36) · [Independent review](verification/liat-review.md)
2. **Technical correction.** A byte-level mismatch now awards the detector 10 points and logs the forfeit. Standings compare total points, then fewer false accusations, and report a tie when both are equal. Strict analysis rejects full credit for exact copies and requires a meaningful similarity margin. [Technical commit](https://github.com/greenlivnat/HW4/commit/31560a2) · [Regression cases](tests/test_game_corrections.py) · [Rules](RULES.md)
3. **Scoring verification.** All 20 tests passed at the scoring-correction milestone. Codex checked all 36 mailbox deliveries and all six key hashes, reproduced the official 30–29 result and verified the 150-line Python limit. [Captured execution](verification/liat-final-execution.txt) · [Strict-judge findings](debate.md#8-post-audit-corrections)
4. **Reliability Lab and clean replay.** Liat specified a frozen set of labeled cases, explicit baselines and an independent environment. Codex committed the labels before measuring, then built and reproduced the benchmark. All 26 tests passed with zero skips. [Plan](PLAN.md) · [LIAT-04](PROMPTS-LIAT.md#liat-04--innovation-reproducibility-and-final-enhancement) · [Clean execution](judge-lab/verification.txt)

## What Is Different Here? – Innovation Beyond the Assignment

| Conventional approach | Our innovation | Measured evidence | Added value | Limitations |
|---|---|---|---|---|
| Report game scores from the original pipeline | Independent Codex reimplementation of matching and scoring | All six official rows reproduced | Checks the scoring pipeline with separate logic | Shares the embedding model |
| Evaluate only ordinary detector answers | Exact-copy stress test on archived keys | v1 awarded copies 58/60 | Reveals full credit for repeated false statements | The copies start with perfect knowledge of the fake claims |
| Use a raw cosine threshold for corrections | Strict correction comparison with an explicit tolerance and exact-copy guard | Tolerant strict replay scored copies 30/60 versus v1’s 58/60 | Reduces one failure mode without changing official v1 results | Real strict replay also dropped to 58/60 |
| Rely on the detector’s key verdict | Independent SHA-256 rehashing and verification of mailbox payloads | Six commitments and 36 recorded deliveries matched | Checks the archived evidence and verifies order from the log | Archived records cannot establish live isolation |
| Interpret the larger final score as stronger ability | Check full-catch counts and report statistical limits | Fisher’s exact p = 1.0 for 8/9 versus 9/9 | Qualifies the difference between the official result and a general ability claim | Only six turns with clustered fakes |
| Infer judge reliability from one game | Standalone Reliability Lab with frozen, checkable synthetic labels | Both judges matched claims at 94.4%. Correction accuracy was 25.0% for v1 and 37.5% for v2. | Isolates correction quality and exposes category-level trade-offs | Four fictional records, single-fake matching and deliberate class imbalance |

![AI Judge Reliability Lab accuracy and correction errors by category](judge-lab/comparison.png)

The lab is separate from the historical game. Strict v2 still accepted 19 of 24 wrong corrections and rejected one of eight correct corrections. The chart, both result CSVs and the environment record reproduced byte-for-byte in a fresh Windows Python 3.11.9 environment. [Lab analysis](judge-lab/README.md) · [Case results](judge-lab/cases-results.csv) · [Metrics](judge-lab/metrics.csv) · [Lab implementation](https://github.com/greenlivnat/HW4/commit/f74818d)
