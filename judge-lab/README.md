# AI Judge Reliability Lab

This standalone benchmark tests the original cosine judge and the current strict variant against 36 submissions across four fictional records. Each fixture supplies the true record, its altered version, a detector claim and correction, the two expected labels, and a rationale. The fixture labels were committed in [d53b630](https://github.com/greenlivnat/HW4/commit/d53b630) before measurement. Both variants call the production scorer. Their thresholds and rules were held fixed. This is a separate diagnostic from the archived six-turn game. [Fixtures](fixtures.csv) · [Runner](run.py) · [Regression tests](../tests/test_judge_lab.py)

## What the metrics mean

- **Claim matching** checks whether a submitted claim identifies the keyed fake. The 36-case denominator includes four false accusations. A positive result means the scorer matched the claim, including cases that earned half credit.
- **Matched correction** measures full-credit acceptance for gold accusations the judge matched. Gold false accusations are excluded because their corrections have no applicable correctness label.
- **End-to-end correction** includes every gold accusation, even if the judge misses the claim. A miss yields no full credit. Both correction denominators are 32 in this run because both judges matched all gold accusations.
- **False acceptance** is incorrect corrections awarded full credit, divided by incorrect corrections in the applicable set. **False rejection** is correct corrections denied full credit, divided by correct corrections. An empty CSV rate means its denominator was zero. TP/TN/FP/FN count the expected-versus-actual decisions at each stage.

## Measured results

| Stage | Judge | N | TP | TN | FP | FN | Accuracy |
|---|---|---:|---:|---:|---:|---:|---:|
| Claim matching | v1 and v2, each | 36 | 32 | 2 | 2 | 0 | 94.4% |
| Matched correction | v1 | 32 | 8 | 0 | 24 | 0 | 25.0% |
| Matched correction | v2 | 32 | 7 | 5 | 19 | 1 | 37.5% |
| End-to-end correction | v1 | 32 | 8 | 0 | 24 | 0 | 25.0% |
| End-to-end correction | v2 | 32 | 7 | 5 | 19 | 1 | 37.5% |

Strict v2 prevented full credit on all four exact copies and one of four wrong-number corrections. It still accepted all wrong dates, wrong names, negations and causal reversals (four each). It rejected one of four correct paraphrases, `03-paraphrase`, that v1 accepted. Both judges falsely matched the two true but overlapping claims and rejected the two unrelated claims. Correction false acceptance fell from **24/24 (100%)** to **19/24 (79.2%)**. False rejection rose from **0/8 (0%)** to **1/8 (12.5%)**. Accuracy improved on this suite, but most wrong corrections still earned full credit. [Case decisions](cases-results.csv) · [Metrics by category and stage](metrics.csv) · [Chart](comparison.png)

The cases are deliberately contrastive, with repeated sentences from four records, single-fake matching and an uneven class mix. Their aggregate accuracy is specific to this benchmark. They offer no estimate of rates in ordinary detector outputs or of performance on multiple fakes or multilingual inputs. A human or source-backed rule should check the correctness of changed factual details.

## Reproduce in an isolated environment

Run from the repository root in PowerShell with Windows x64 Python **3.11.9**. Use `py -3.11` to create the new environment, or substitute the full path to a Python 3.11 interpreter. This workflow reads the archived game only if you separately run its independent checker. The first installation and model fetch require network access.

```powershell
$labEnv = Join-Path $env:TEMP ("hw4-lab-" + [guid]::NewGuid().ToString("N"))
py -3.11 -m venv $labEnv
$labPython = Join-Path $labEnv "Scripts/python.exe"
& $labPython -m pip --isolated install --index-url https://pypi.org/simple -r judge-lab/requirements-win-py311.lock
& $labPython -m pip check
$env:HF_HOME = Join-Path $labEnv "model-cache"
$env:HF_HUB_CACHE = Join-Path $env:HF_HOME "hub"
$env:HF_HUB_OFFLINE = "0"
$env:HF_HUB_DISABLE_IMPLICIT_TOKEN = "1"
$env:HW4_MODEL_REVISION = "bf8b056651a2c21b8d2565580b8569da283cab23"
& $labPython judge-lab/run.py --output (Join-Path $labEnv "results")
$env:HF_HUB_OFFLINE = "1"
& $labPython -m pytest -v -rs
```

The runner always uses the pinned `minishlab/potion-base-8M` revision above. The environment variable pins the original real-embedding test to the same snapshot. Verify that `test_real_cosine_made_up_turn` says **PASSED**. Codex installed the locked packages in a fresh Windows venv, downloaded the public snapshot into a fresh model cache, ran the lab from outside the repository directory, and passed **26 tests with zero skips**. The independent replay reproduced the committed CSVs, PNG and environment record byte-for-byte. The first sandboxed package installation could not resolve dependencies. The public PyPI retry succeeded. Only this operating system and dependency set were tested. [Exact dependencies](requirements-win-py311.lock) · [Model and runtime record](environment.json) · [Execution output](verification.txt)

The execution output shows real shell results with local paths removed. The background shell did not provide a visible terminal surface to capture.
