# HW4 enhancement plan | LIATLVNT

Baseline: public main at `66846bf`, clean working tree, 20 tests passed with the cached real model. Liat directed this pass to demonstrate an original implemented feature, predefined test expectations, clean-environment reproducibility and incremental CLI work.

## Steps and acceptance criteria

1. Freeze the synthetic benchmark in Git before measurements. Use four fictional fact records and 36 labeled submissions spanning correct copies of the reference, paraphrases, exact copies of a fake, numbers, dates, names, negation, causal reversal and false accusations. Each gold decision must be checkable from the supplied facts.
2. Implement the standalone AI Judge Reliability Lab using the existing v1 and v2 scorer. Keep judge thresholds fixed. Report claim matching and correction acceptance separately, including confusion counts, accuracy, errors by category and a Python-generated chart. Correction-only metrics cover matched gold accusations. Also report end-to-end acceptance for all gold accusations. Use a fallible-judge interpretation even if a category gets worse.
3. Verify from an isolated Python 3.11 environment with pinned dependencies and an exact model revision where available. Run automated tests with the actual model and produce lab outputs in a fresh directory. Verify generated results and the chart.
4. Preserve all original six-turn evidence and Livnat's prompt record. Audit the archived game read-only, check the 150-line limit and links, capture genuine CLI output, and add a screenshot only if a real terminal is available.
5. Commit the plan and labels before measurement, commit the implementation and outputs, and commit the documentation separately. Verify public access and both authors after a standard push.

## Verification record

- [d53b630](https://github.com/greenlivnat/HW4/commit/d53b630) froze the plan and all 36 fixtures before scoring.
- [f74818d](https://github.com/greenlivnat/HW4/commit/f74818d) added the lab, test fixtures, pinned dependency lock and measured outputs. No judge threshold or gold label was tuned.
- The sandboxed package-install attempt could not resolve the pinned packages. The public PyPI retry installed all 36 locked distributions in a clean Windows venv, and the public model snapshot was downloaded into a fresh cache. All 26 tests passed with no skips. Running the lab outside the repository reproduced both CSVs, the PNG and the environment record byte-for-byte.
- The independent archive audit confirmed six commitments, 36 deliveries and the official 30-29 result. The original archive paths matched the baseline. Genuine text output documents the run. The background shell had no visible terminal for a screenshot.

[Lab method and findings](judge-lab/README.md) | [Execution evidence](judge-lab/verification.txt)
