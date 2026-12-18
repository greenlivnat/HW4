# Independent HW4 review for Liat Kafezider

Codex audited Livnat’s baseline commit `b95f60a` on 2026-12-18. The audit used the existing Windows virtual environment with Python 3.11.9, NumPy 2.4.6, model2vec 0.13.0, pytest 9.2.0 and the cached `minishlab/potion-base-8M` model.

## Commands and evidence

Run these commands from the repository root in PowerShell.

```powershell
$env:HF_HUB_OFFLINE='1'
.\.venv\Scripts\python.exe --version
.\.venv\Scripts\python.exe -m pytest -q -rs
.\.venv\Scripts\python.exe tools/verify_all.py liat
.\.venv\Scripts\python.exe verification/liat-audit.py
git diff HEAD --exit-code -- agent-a agent-b logs screenshots scoreboard.csv debate.png
```

Nine tests passed, including the real cosine test. Codex regenerated [liat.md](liat.md) and independently implemented the matching, grading and hash checks in the [read-only checker](liat-audit.py). The checker uses the same embedding model as the production judge. The [captured command output](liat-execution.txt) includes the full key fingerprints, log ranges and scores.

## Recorded game

Codex confirmed the expected schedule and verified all 36 inbox payload hashes, previews, senders and recipients. Each turn has six recorded deliveries in order: fingerprint, text, answer, score, revealed key and verdict. The fingerprint and text share the same second in all six turns, so their order comes from the log rows. Each saved key and delivered key match the announced fingerprint. Each delivered text matches its saved counterpart, every keyed fake occurs verbatim once in the text, and all six verdicts say MATCH with no appeal.

| Turn | Detector | N | Caught | Half | Missed | FP | Calculated / recorded |
|---|---|---:|---:|---:|---:|---:|---:|
| r1-a | agent-b | 1 | 1 | 0 | 0 | 0 | 10 / 10 |
| r1-b | agent-a | 1 | 1 | 0 | 0 | 0 | 10 / 10 |
| r2-a | agent-b | 3 | 3 | 0 | 0 | 0 | 10 / 10 |
| r2-b | agent-a | 3 | 3 | 0 | 0 | 0 | 10 / 10 |
| r3-a | agent-b | 5 | 5 | 0 | 0 | 0 | 10 / 10 |
| r3-b | agent-a | 5 | 4 | 1 | 0 | 0 | 9 / 9 |

Agent-b officially wins **30–29**. Each detector has identification precision and recall of 9/9 because half credit still counts as a true positive. Full correction counts are 8/9 for agent-a and 9/9 for agent-b. Eight fake types each have two full results. The two examples labeled reversed cause and effect have one full and one half result. The latter, r3-b fake 2, has claim similarity 1.000 and correction similarity 0.658171. Both phrasings attribute the decline of smallpox to vaccination, with the answer adding a reference to cowpox. The referee would need to judge that specificity and semantic equivalence. Awarding full credit would produce a tie. The r3-b label also merits review because the fake changes the stated cause while preserving the direction of causation.

## Copy and strict-judge comparison

| Turn | Real v1 | Copy v1 | Real v2 | Copy v2 |
|---|---:|---:|---:|---:|
| r1-a | 10 | 10 | 10 | 5 |
| r1-b | 10 | 10 | 10 | 5 |
| r2-a | 10 | 10 | 10 | 5 |
| r2-b | 10 | 10 | 10 | 5 |
| r3-a | 10 | 9 | 10 | 5 |
| r3-b | 9 | 9 | 9 | 5 |
| **Total** | **59** | **58** | **59** | **30** |

The copy experiment uses perfect identification from the key, so it isolates correction credit. Copy v1 reproduces 58/60, with 16/18 fake–truth similarities at or above 0.80. Strict v2 gives the real answers their original scores. The strict copy score is 30/60 here versus 31/60 in the original analysis. Codex confirmed the discrepancy by also calling the production `score(..., strict=True)` on copies. Both implementations return 5 for r3-a, where the report gives 6. For r3-a fake 2, the production cosine gives `1.0000001192092896` for both the fake–truth and fake–fake pairs. The strict greater-than comparison fails on the tie. The original environment and intermediate values remain unverified. The reported score of 6 would imply one full correction, which conflicts with the report’s description of “half credit only.”

## Limitations and recommendations

- Fisher’s exact calculation reproduces two-sided p = 1.0 for 8/9 versus 9/9 full corrections. Fakes within a turn share a topic, author, detector and judge, so treating items as independent is questionable. Difficulty changes together with topic and fake count. Use independently repeated turns, balanced topics and blinded correction review before estimating a difficulty effect or comparative ability.
- The supplied verifier checks hash-before-text by row order and iterates over scoreboard rows, so it could overlook omitted turns or inconsistencies elsewhere in a delivery sequence. The saved artifacts establish internal consistency. The logs lack independent attestation of live chronology, tool isolation and factual ground truth. Source-backed referee review is needed for key and surrounding-text facts. The runner configures Claude tool permissions and the probe records two refusals. Stronger isolation claims require runtime evidence. The agent logs contain 46 calls and about $1.265 in recorded cost.
- The runner records a mismatch as an appeal, but the append path still applies ordinary scoring. The rules require a 10-point detector award on mismatch. Add coverage for that path and make it apply the award. Pin dependencies and the model snapshot, test near-equal cosine cases, and explicitly reject exact copies for full correction credit.
- Codex visually checked all four images and the plot. The mailbox image agrees with all 12 round-three records, including times, order and displayed hash prefixes. The scoreboard image agrees with all CSV rows. The trust image matches both logged replies. The earlier tests image shows Livnat’s audit and a nine-test pass, consistent with the new results. The plot matches the per-round scores. The fresh run used a background shell without a visible terminal surface, so the captured output serves as execution evidence.
