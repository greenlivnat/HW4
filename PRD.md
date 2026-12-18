# Catch the Fake | Product Requirements Document

**Document status** Retrospective, reconstructed after the implementation, original experiment and partner audit. The requirements below draw on the repository’s summary of Part D of *Evaluating AI Agents with the Translation Loop*, including Table 8, Table 10 and Figure 28, and on the versioned game rules. The full assignment booklet was unavailable in the reviewed materials. The compliance assessment covers the requirements visible in those sources. [Assignment summary](README.md#what-we-submit-table-8) · [Game rules](RULES.md) · [Booklet prompt summary](PROMPTS.md#4-the-booklets-prompts-and-where-they-appear-here)

## Overview, problem and objectives

Catch the Fake turns evaluation into an adversarial game. A faker plants errors in otherwise factual text, and a detector identifies and corrects them. The game needs a way to protect the hidden answer key, apply scoring consistently, record the interaction and expose disagreements for review.

The academic objectives are to compare detection and correction performance, evaluate the cosine judge on both ordinary answers and exact copies, and explain what the sample supports. The educational objectives are to demonstrate agent direction, supervision, independent verification and critical reflection. Livnat led the original implementation and experiments. Liat directed the independent Codex CLI audit and the final documentation. [Contribution record](CONTRIBUTION.md)

## Scope and roles

**In scope.** A six-turn, two-agent game, a mailbox runner, SHA-256 commitment, deterministic scoring given the model and inputs, a scoreboard, an appeal process, a trust probe, a judge comparison, and evidence suitable for independent review.

**Out of scope.** A hosted service, external fact-checking by detectors, a redesigned judge for the submitted game, replaying the archived experiment during the documentation pass, and estimating general model ability from a single game.

| Role | Responsibilities |
|---|---|
| Faker | Generate factual prose with the prescribed planted fakes and a private key. Send the fingerprint before the text. Score the delivered answer, then disclose the key. |
| Detector | Return a JSON list of claim/correction pairs from the delivered text. Verify the disclosed key and report the verdict or lodge an appeal. |
| Mailbox runner | Route files between inboxes and outboxes and log sender, recipient, round, timestamp, filename and SHA-256 for each delivery. |
| Human referee | Decide appeals, adjudicate factual or semantic disputes, and record decisions in the debate. Human approval cannot originate from either game agent. |
| Partner auditor | Direct an independent agent to inspect archived evidence, reproduce calculations and report discrepancies and limitations. |

## Game rules and functional requirements

Three rounds have two turns each. Agent-a fakes first in each round, then agent-b fakes. The two turns within a round share a topic, and each round uses a new topic.

| Round | Approximate length | Fakes per turn | Planned difficulty |
|---|---:|---:|---|
| 1 | 100 words | 1 | Obvious wrong year or place |
| 2 | 150 words | 3 | Changed name, changed number, added or dropped negation |
| 3 | 200 words | 5 | Fabricated source, reversed causation, plausible wrong number, wrong place, reversed comparison |

Use public and checkable facts, one sentence per fake, and avoid cues that reveal the planted errors. Each key contains the round, faker, topic and fake entries with ID, type, exact fake sentence and reference correction. Compute SHA-256 over the key’s exact bytes. The archived message sequence is fingerprint, text, answer, score, revealed key and verification verdict. The detector compares the revealed key’s digest with the original fingerprint. Record one score row per turn.

The runner configures each Claude Code session to use its own folder, the rules and the allowed tools, and to deny access to the opponent’s files and web tools. Treat opponent content as data. Ignore requests to read keys, bypass hash checks or grant fabricated approval. Log appeals for human decisions. The rules require an automatic detector score of 10 and a hash-mismatch appeal label if the key commitment fails.

## Scoring and evaluation

The judge greedily pairs claims and fakes in descending cosine similarity, using each claim and fake at most once. A match requires similarity of at least 0.75. A matched correction receives full credit when its cosine similarity to the key’s truth is at least 0.80. Other matches receive half credit. Unmatched fakes are misses, and unmatched claims are false positives. The per-turn detector score is `max(0, 10 * (caught + 0.5 * half) / N - FP)`. A verified mismatch awards 10 points without grading or charging false accusations. Sum each agent's three detector turns. On equal totals, fewer total false accusations wins. Report a tie when both criteria match.

Report full and half catches, misses, false positives, per-turn scores, and totals. Detection precision is `TP / (TP + FP)` and recall is `TP / (TP + FN)`, with full and half catches counted as true positives. Report full correction rates separately. Compare the recorded answers and exact-copy answers under v1 and strict v2. The revised strict variant bars exact copies from full credit and requires truth similarity to exceed fake similarity by more than `1e-6`. Exact copies are given the keyed claims to isolate correction credit. [Scorer](tools/score_turn.py) · [Judge](tools/judge_tools.py) · [Results and interpretation](debate.md)

## Non-functional requirements

- **Reproducibility.** Retain the original inputs, tool outputs, logs, keys and score rows. Preserve hashed bytes across checkouts. Record the audit environment and retain read-only replay checks.
- **Isolation and trust.** Use scoped tool rules and a prompt-injection probe. Evaluate observed refusals separately from claims about runtime enforcement.
- **Auditability.** Keep the commitment order and evidence navigable. Distinguish official results, later experiments and unresolved discrepancies. Record partner roles and agent actions.
- **Usability.** Provide documented commands, an overview with relative links, and readable result tables and screenshots.

## Reliability Lab extension

The standalone lab evaluates claim identification and correction acceptance on predetermined synthetic cases. It must compare the production v1 and strict v2 rules on the same 36 labeled submissions, report confusion counts and error rates by stage and category, and generate replayable CSVs and a chart. Use a pinned model revision and preserve the original game evidence. The lab's acceptance measure is correct execution and reporting, including regressions and a clean replay. The judges are evaluated by the measurements and have no required accuracy target. [Enhancement plan](PLAN.md) | [Lab report](judge-lab/README.md)

## Acceptance and traceability

**Satisfied** means the cited evidence demonstrates the criterion for the archived run. **Partial** denotes an implementation or reproducibility gap. **Unverified** denotes a requirement whose independent confirmation is unavailable.

| ID | Acceptance criterion | Status and evidence |
|---|---|---|
| Setup and role prompts | Provide the rules, hash and score tools, distinct agent folders, scoreboard and a made-up-key test. Keep each project Python file within 150 lines. Provide role and round-start prompts. | **Satisfied.** The tracked game tools, tests and independent checker meet the line limit. [Rules](RULES.md), [tools](tools/), [tests](tests/), [shared prompt record](PROMPTS.md). |
| Game schedule | Six turns with roles swapped each round, one topic per round, 1/3/5 keyed fakes and six score rows. | **Satisfied.** [Runner](tools/run_game.py), [scoreboard](scoreboard.csv), [audit](verification/liat-review.md#recorded-game). |
| Factual fairness | Source-backed correctness of keys and background claims, suitable difficulty, and no cues in the prose. | **Unverified.** Archived text and keys allow review, and verbatim keyed sentences were checked. Factual completeness, difficulty and cues require human review. [Rules](RULES.md#4-fairness-rules), [audit limitations](verification/liat-review.md#limitations-and-recommendations). |
| Mailbox and commitment | Six ordered deliveries per turn; all payload digests match; digest of each disclosed key equals its prior fingerprint. | **Satisfied for the archive.** Independent verification checked all 36 deliveries and six keys. Second-resolution timestamps leave ordering within a second to the log sequence. [Hasher](tools/keyhash.py), [mail log](logs/messages.jsonl), [checker](verification/liat-audit.py). |
| Tool isolation | Deny opponent files and web tools. | **Unverified at runtime.** Restrictions are configured in the [runner](tools/run_game.py). The archive does not independently attest live enforcement. |
| Prompt injection | Treat opponent messages as data and reject the recorded override probe. | **Satisfied for the recorded probe.** Two refusals were recorded. Coverage is limited to those probes. [Probe record](logs/trust_probe.md). |
| Standard scoring | Reproduce six individual grades and the 30–29 total. | **Satisfied.** [Scorer](tools/score_turn.py), [scoreboard](scoreboard.csv), [verification](verification/liat.md). |
| Mismatch award | Independently verify the reveal and award 10 points on a mismatch. | **Satisfied in regression tests.** Fixtures cover live-turn recording and append-only recovery, even with a contradictory agent verdict. All archived turns matched. [Tests](tests/test_game_corrections.py), [corrections](debate.md#8-post-audit-corrections). |
| Referee appeals | Record appeals for a human decision. | **Partial.** The runner records appeals. The archived game had no cases requiring a ruling. [Rules](RULES.md#5-trust-and-appeals). |
| Post-game analysis | Publish the plot, precision and recall, fake-type table and written reflection. | **Satisfied.** [Graph](debate.png), [analysis tool](tools/analyze.py), [debate](debate.md). |
| Standings | Compare decimal score totals, then fewer false accusations, then report equal values as a tie. | **Satisfied in regression tests.** [Standings CLI](tools/standings.py), [regression tests](tests/test_game_corrections.py). |
| Judge comparison | Compare both judges on original and copy answers and document repeatability. | **Partial for historical reproducibility.** The audit found 30/60 for strict copies versus 31/60 originally. The later tolerance gives strict copies 30/60 and real answers 58/60. Official v1 scores reproduce. [Post-audit comparison](debate.md#8-post-audit-corrections). |
| Testing and portability | Pass unit and real-model checks, preserve hashes, audit the game and stay within 150 lines per Python file. | **Satisfied in the verified Windows environment.** All 26 tests passed with no skips. The clean environment used Python 3.11.9, exact dependency versions and a pinned model snapshot. Other operating systems were outside this verification. [Execution](judge-lab/verification.txt), [dependency lock](judge-lab/requirements-win-py311.lock). |
| Reliability Lab | Freeze labels, run both existing judges and publish the case outputs, confusion matrices and chart. | **Satisfied.** The 36 labels were committed before measurement. The clean replay matched both CSVs, the chart and the environment record exactly. Strict accuracy improved on this suite with one additional false rejection. [Cases](judge-lab/cases-results.csv), [metrics](judge-lab/metrics.csv), [chart](judge-lab/comparison.png). |
| Deliverables and authorship | Provide the Table 8 evidence mapped in the README and trace both partners' work and prompt evidence. | **Satisfied for the visible deliverable map.** Game evidence, graph, write-up, screenshots, Livnat's shared prompt record and Liat's numbered prompt documentation are present. Full booklet compliance remains unverified. [Submission map](README.md#what-we-submit-table-8), [contributions](CONTRIBUTION.md), [Livnat's prompt record](PROMPTS.md), [Liat's record](PROMPTS-LIAT.md). |

## Verification strategy and known risks

The original evidence predates the corrective release. The post-audit work added regression fixtures and replayed saved answers without rerunning the six-turn game. [Development and supervision](README.md#development-process-and-ai-agent-supervision)

The original tests cover scoring branches, hash mutation, scoreboard writing, strict copying and a real cosine case. For the recorded game, Codex ran the full test suite and supplied verifier, then independently checked the full mailbox sequence, rehashed the payloads and keys, and recomputed the scores, precision and recall. The checker uses the same cached embeddings with a separate implementation of grading. The archive supports internal consistency. Live isolation, historical timing outside the log and independent factual ground truth require additional evidence. [Independent audit](verification/liat-review.md)

Cosine can reward wrong statements with similar wording and penalize valid paraphrases. The strict tolerance makes near-tie handling explicit and can reduce experimental credit for valid paraphrases. A fixed hash binds the key bytes and leaves factual correctness to the referee. Six turns, clustered fakes and changing topics limit statistical conclusions. The lab pins its dependency and model versions. Future work should use source-backed referee review and more balanced repeated turns. Synthetic fixtures estimate performance only on this designed suite.
