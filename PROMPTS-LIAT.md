# Liat's Codex CLI prompt record

**Owner** Liat Kafezider (`liatkaf`). Scope: her independent Catch the Fake audit and the final submission documentation. The four verbatim prompts below were recovered from user-only local Codex history and matched against the corresponding session user messages. The record contains the four scoped prompts and the relevant project evidence.

## LIAT-01 | Independent agent-led audit

**Purpose and expected deliverables.** Direct Codex to inspect the project, rerun the supplied tests and verifier, independently check the six-turn archive and judge comparisons, document findings, and publish the resulting contribution within evidence-preservation constraints.

**Actual outcome.** Codex passed nine tests, verified 36 deliveries and six commitments, reproduced the official 30-29 score, and found the 30/60 strict-copy result and missing mismatch award. It produced five verification artifacts and updated the contribution record. GitHub attributed audit commit `9c47e36` to `liatkaf` and all six files were verified publicly accessible.

**Supervision and lesson.** Liat set the tool, preservation, attribution and publication constraints. Codex selected the read-only verification method, controlled the environment using the cached model and separated test reproduction from independent checking. The request for a fresh screenshot yielded captured terminal output because the background shell had no visible terminal. A narrow acceptance statement such as full delivery-order and digest verification makes the criteria easier to audit.

**Evidence.** [Verification](verification/liat.md), [review](verification/liat-review.md), [agent log](verification/liat-agent-log.md), [checker](verification/liat-audit.py), [execution output](verification/liat-execution.txt).

<details>
<summary>Verbatim historical user prompt</summary>

````text
# HW4 – Independent Agent-Led Audit and Partner Contribution

## Context

I am Liat, GitHub user `liatkaf`, a student in the Generative AI course at Bar-Ilan University.

My partner, Livnat (`greenlivnat`), implemented the initial solution for Homework 4 – Catch the Fake.

Repository: https://github.com/greenlivnat/HW4

The repository has already been cloned locally, and a Python virtual environment with the required dependencies has been prepared.

A preliminary manual execution of the audit script succeeded. However, the educational objective is to demonstrate my ability to direct, supervise, and evaluate an autonomous AI agent.

You are responsible for conducting a fresh, independent audit.

## Phase 1 – Understand the project

- Inspect the repository structure and Git history.
- Read README.md, RULES.md, CONTRIBUTION.md, debate.md, and the relevant Python scripts.
- Understand the game mechanics, agent isolation, scoring methodology, hash verification, and experimental findings.
- Identify potential weaknesses, inconsistencies, and unsupported conclusions.
- Do not assume that my partner's implementation or conclusions are correct.

## Phase 2 – Execute independent verification

Use the existing Python environment:

`.\.venv\Scripts\python.exe`

- Review the verification script before executing it.
- Run the complete automated test suite.
- Independently verify all six game turns.
- Verify the SHA-256 fingerprints and message delivery order.
- Recalculate the scores and compare them against scoreboard.csv.
- Independently review precision, recall, and the reported winner.
- Verify the copy-attack experiment and the strict judge comparison.
- Review the statistical conclusions and their limitations.
- Cross-check the existing screenshots against the recorded results.

Do not merely repeat the existing verification report. Perform actual checks and document the evidence.

## Phase 3 – Document my contribution

- Regenerate verification/liat.md using actual execution results.
- Create verification/liat-review.md containing the independent review, commands executed, findings, limitations, and recommendations.
- Create verification/liat-agent-log.md documenting the agent's objectives, actions, decisions, verification methods, and outcomes.
- Capture authentic execution screenshots where technically possible. Never fabricate screenshots.
- Clearly distinguish between verified findings, assumptions, and issues requiring human judgment.
- Update CONTRIBUTION.md to accurately reflect my actual contribution through Codex.
- Do not claim that I personally performed work that was executed by the agent.

## Phase 4 – Protect the existing work

- Preserve Livnat's original game results, logs, keys, and screenshots.
- Do not rerun the original game.
- Do not overwrite the existing experimental evidence.
- Do not use Claude Code or additional paid AI services.
- Do not introduce unnecessary dependencies or unrelated features.
- Use only Codex CLI and the existing Python environment.

## Phase 5 – Publish the contribution

- Verify Git author identity and GitHub authentication.
- Review all changes before committing.
- Commit only the relevant audit and contribution files under my GitHub identity.
- Push to the existing shared repository if authorized.
- Never force-push, overwrite another contributor's work, or bypass access restrictions.
- Verify that the published files are publicly accessible.

## Execution instructions

Execute autonomously without asking unnecessary questions or pausing for intermediate feedback.

Make reasonable assumptions where necessary and document them.

If an operation is blocked by permissions, continue with all other independent tasks and report the blocker at the end.

Minimize token consumption without compromising verification quality.

## Final report

Provide a concise report containing:

1. Tasks completed.
2. Automated test results.
3. Independent audit findings.
4. Issues discovered and recommendations.
5. Files created or updated.
6. Evidence of autonomous agent execution.
7. Git commit hash and publication status.
8. Remaining blockers, assumptions, and limitations.
````

</details>

## LIAT-02 | Final documentation and submission readiness

**Purpose and expected deliverables.** Produce the retrospective PRD and Liat's individual prompt record, update README, debate and contribution documentation, check submission evidence, and publish a documentation-only commit.

**Actual outcome.** Codex matched both prompts to the local session, prepared the five documentation files, traced game requirements to archived evidence and preserved the original experimental data and scorer. Livnat published the shared Claude Code prompt record during this pass. Her dedicated PROMPTS-LIVNAT.md was absent from the shared branch. The full assignment booklet was unavailable in the reviewed materials.

**Supervision and lesson.** Liat specified authorship boundaries, authorized documentation publication and directed Codex to preserve the original experiment and scoring implementation. Codex treated repository citations to the assignment as indirect evidence and set the compliance status accordingly. Keeping verified, partial and unverified requirements explicit makes the handoff clearer for the lecturer.

**Evidence.** [PRD](PRD.md), [README](README.md#independent-verification-and-partner-contributions), [debate addendum](debate.md#7-independent-audit), [contribution record](CONTRIBUTION.md).

<details>
<summary>Verbatim user prompt for this documentation pass</summary>

````text
# HW4 – Final Documentation and Submission Readiness

## Context

The shared Homework 4 project, "Catch the Fake", has been implemented by Livnat (`greenlivnat`) and independently audited by Liat (`liatkaf`) using Codex CLI.

Repository: https://github.com/greenlivnat/HW4

Liat's independent audit was published in commit `9c47e36`.

The objective is to complete the academic documentation and clearly demonstrate both partners' individual contributions, including their ability to direct, supervise, and evaluate AI agents.

## 1. Update README.md

- Preserve the existing design, language, structure, and project description.
- Add a section titled "Independent Verification and Partner Contributions".
- Describe Livnat's original implementation and Liat's independent Codex-led audit.
- Summarize the verified results and the issues discovered during the audit.
- Add relative links to PRD.md, PROMPTS-LIAT.md, CONTRIBUTION.md, debate.md, and all five Liat verification artifacts.
- Explain that each partner maintains her own prompt documentation file.
- Livnat will independently create PROMPTS-LIVNAT.md. Add a link to her file only if it already exists.
- Ensure the lecturer can easily navigate to all important project evidence.

## 2. Create PRD.md

Create a professional, shared Product Requirements Document based on the actual project and available assignment requirements.

Include:

- Project overview and objectives.
- Problem statement.
- Academic and educational objectives.
- Project scope and out-of-scope items.
- Agent roles and responsibilities.
- Functional requirements.
- Non-functional requirements.
- Game rules and difficulty levels.
- Agent communication and isolation requirements.
- SHA-256 commitment and verification mechanism.
- Scoring methodology.
- Prompt injection protection.
- Human referee and appeal mechanism.
- Evaluation metrics.
- Acceptance criteria.
- Testing and verification strategy.
- Known limitations and risks.
- Deliverables and submission requirements.
- Requirements traceability to implementation files and verification evidence.

Clearly identify this PRD as retrospective documentation reconstructed from the implemented project and available requirements. Do not claim that it existed before development.

Distinguish requirements that are satisfied from those that are partially satisfied or not independently verified.

## 3. Create PROMPTS-LIAT.md

Create a dedicated personal prompt documentation file named exactly:

`PROMPTS-LIAT.md`

This file belongs exclusively to Liat (`liatkaf`) and must document her actual work with Codex CLI.

Livnat will independently create her own file, `PROMPTS-LIVNAT.md`. Do not create, modify, or reconstruct Livnat's personal prompt documentation.

Include, where supported by available evidence:

- Liat's project context and objectives.
- Initial Codex instructions.
- Independent audit prompt.
- Automated testing and verification instructions.
- Instructions for reviewing the original implementation.
- Instructions for investigating scoring discrepancies.
- Evidence preservation constraints.
- GitHub publication instructions.
- Documentation and quality assurance prompts, including this prompt.
- Prompt objectives, constraints, expected outputs, and observed outcomes.
- Agent decisions and actions.
- Human supervision and approval points.
- Lessons learned from prompt design and agent supervision.

Recover exact historical prompts from accessible local Codex session history and existing project evidence when available.

For each documented prompt, include:

- Prompt identifier.
- Purpose.
- Exact prompt text, when available.
- Expected deliverables.
- Actual outcome.
- Relevant evidence or repository files.
- Limitations and lessons learned.

Clearly distinguish between:

- Verbatim historical prompts.
- Prompts reconstructed from available evidence.
- Prompts proposed for future improvements.

Never fabricate historical prompts or present reconstructed prompts as original instructions.

Do not expose credentials, API keys, private conversations, or unrelated personal information.

## 4. Update debate.md

Add a concise independent audit section covering:

- Successful reproduction of all six official game scores.
- Verification of all 36 recorded mailbox deliveries.
- Nine successful automated tests.
- The strict-judge discrepancy: 30/60 versus the previously reported 31/60.
- The missing automatic 10-point award in the hash-mismatch scoring path.
- Statistical limitations.
- Recommendations for future improvements.

Preserve the original results and distinguish them from subsequent audit findings.

## 5. Verify and update CONTRIBUTION.md

Ensure the contribution record accurately distinguishes:

- Livnat's original implementation and experiments.
- Liat's agent supervision, independent verification, critical analysis, and documentation work.
- Work performed by Claude Code.
- Work performed by Codex CLI.
- Human decisions and approvals.
- Each partner's individual prompt documentation.

Add a direct relative link to PROMPTS-LIAT.md.

Mention that Livnat maintains her own separate prompt documentation file. Link to it only if it exists.

Do not attribute agent-executed tasks directly to either student as manual work.

## 6. Final Quality Assurance

- Verify consistency across all documentation files.
- Verify all relative links.
- Cross-check numerical claims against recorded evidence.
- Check the available assignment requirements.
- Identify missing deliverables or unsupported claims.
- Preserve all original experimental evidence.
- Review the complete Git diff before committing.
- Ensure Liat's individual contribution is clearly identifiable throughout the repository.
- Verify that PROMPTS-LIAT.md contains only Liat's relevant prompt history.

## 7. Publication

- Commit only the relevant documentation changes.
- Use Liat's GitHub identity (`liatkaf`).
- Push to the existing shared repository.
- Verify successful publication and public accessibility.

Never force-push or overwrite another contributor's work.

## Execution Instructions

Execute autonomously without asking questions or pausing for intermediate feedback.

Do not rerun the original game or completed experiments.

Do not modify the original scoring implementation.

Do not modify Livnat's personal prompt documentation.

Use Codex CLI only.

Minimize token consumption.

Make reasonable assumptions and document them. If evidence is unavailable, continue with all other tasks and report the limitation.

## Final Report

Return a concise report containing:

1. Files created and updated.
2. PRD completeness.
3. PROMPTS-LIAT.md completeness.
4. Missing historical prompts, if any.
5. Assignment compliance status.
6. Documentation verification results.
7. Git commit hash and publication status.
8. Remaining blockers, assumptions, and limitations.
````

</details>

## LIAT-03 | Final quality improvement and agent supervision

**Objective and supervision.** Liat relayed the lecturer's feedback and specified the false-accusation tie-break, automatic mismatch award, numerical tie handling, Python line limit and separate technical and documentation commits. She defined the protected archive and authorized publication. The prior prompt records the audit-only scope and this prompt authorizes the targeted correction work.

**Agent actions and findings.** Codex synchronized against shared main, recorded the nine-test baseline, and rechecked the archived game. It added runner-side verification and a 10-point mismatch award, decimal standings with the false-accusation tie-break, and a strict similarity margin of `1e-6` with an exact-copy guard. Tests used temporary mailbox/scoreboard fixtures. The original strict-copy report gives 31/60. The audit and the tolerant replay give 30/60. The updated strict replay also gives 58/60 on real answers because a previous full correction in r3-a had a cosine advantage of only about `5.96e-8`.

**Verification and lessons.** All 20 tests passed, all 36 recorded deliveries and six key fingerprints matched, all six official scores reproduced, and every Python file met the 150-line limit. The original experiment, original evidence and Livnat's prompt record were preserved. Codex captured actual shell output. Use fixtures for rule branches the archive never exercised, and record unrounded scores and model versions before attributing a cross-run difference.

**Commits and evidence.** The original independent audit is [9c47e36](https://github.com/greenlivnat/HW4/commit/9c47e36) and the final technical correction is [31560a2](https://github.com/greenlivnat/HW4/commit/31560a2). [Regression tests](tests/test_game_corrections.py) ? [Execution output](verification/liat-final-execution.txt) ? [Numerical findings](debate.md#8-post-audit-corrections)

<details>
<summary>Verbatim user prompt for the final improvement pass</summary>

````text
# HW4 – Final Quality Improvement and Agent Supervision

## Context

I am Liat, GitHub user liatkaf.
Repository: https://github.com/greenlivnat/HW4
Group identifier: LIATLVNT.

My partner Livnat has completed her contribution.
Do not require any further action from her.

Our lecturer's feedback on the previous assignment emphasized:
- CLI-based AI agent development.
- Numbered documentation of actual prompts.
- Visible human guidance, corrections and supervision.
- Incremental development with meaningful Git commits.
- Contributions from both partners.
- A detailed README with screenshots and a PRD.

## Phase 1 – Synchronization and baseline

Safely synchronize the local repository with origin/main.
Preserve all existing work from both partners.
Check the repository status and run the existing tests.
Record the baseline findings.

## Phase 2 – Technical improvements

1. Fix the hash-mismatch scoring path:
   - If a key hash does not match its original commitment,
     the detector must receive 10 points.
   - Record the mismatch appropriately.

2. Implement the lecturer's tie-breaking rule:
   - If both agents have the same total score,
     the agent with fewer false accusations wins.
   - If both criteria are equal, report a tie.

3. Investigate the strict-judge numerical discrepancy
   (31/60 versus 30/60).
   Document the findings and address numerical tie
   handling without altering historical results.

4. Add automated regression tests for all corrected
   behaviors.

5. Preserve the original game results, keys, logs,
   screenshots and experimental evidence.

Do not rerun the original six-turn experiment.

Keep each Python file within the assignment's
150-line limit.

Create a meaningful Git commit for the technical
improvements and regression tests.

## Phase 3 – Documentation improvements

Update README.md with a dedicated section titled:

"Development Process and AI Agent Supervision"

Clearly describe:
- Livnat's original implementation.
- Liat's independent Codex audit.
- Findings identified during the audit.
- Technical corrections.
- Regression tests and final verification.
- The actual contributions of both partners.

Provide links to relevant files, evidence and commits.

Update PRD.md:
- Correct outdated documentation statuses.
- Update requirements and acceptance criteria.
- Distinguish original results from later improvements.
- Preserve its retrospective status.

Update CONTRIBUTION.md to reflect Liat's additional
technical contribution accurately.

Update debate.md with the new findings and corrections
without changing the original experimental results.

## Phase 4 – Personal prompt documentation

Update PROMPTS-LIAT.md.

Add this actual prompt as LIAT-03, in full.

Document its:
- Objective.
- Agent actions.
- Findings.
- Corrections.
- Verification results.
- Lessons learned.
- Relevant commit hashes.

Do not invent historical prompts, user decisions,
timestamps or evidence.

Preserve Livnat's PROMPTS.md unchanged.

Create a meaningful documentation commit.

## Phase 5 – Final quality assurance

- Run all relevant tests.
- Verify the six original game results remain unchanged.
- Verify all key hashes.
- Check documentation consistency.
- Validate relative links and screenshot references.
- Verify both partners' GitHub contributions.
- Capture genuine test execution evidence.
- Add a screenshot only if an actual application or
  terminal screenshot can be captured.

Push all completed improvements to the existing
public repository.

Never force-push or overwrite another contributor's work.

## Execution instructions

Work autonomously from start to finish.
Do not ask me questions or pause unnecessarily.
Make reasonable assumptions where necessary.
Use Codex CLI only.
Minimize token usage.
Do not modify anything unrelated to the assignment.
Do not fabricate evidence or claim unperformed actions.

Report any genuine blockers at the end.

## Final report

Provide a concise summary of:
- Issues corrected.
- Tests passed.
- Files updated.
- Commit hashes.
- Publication status.
- Remaining limitations.
- Recommended self-assessment grade and justification.
````

</details>

## LIAT-04 | Innovation, reproducibility and final enhancement

**Objective and supervision.** Liat relayed lecturer feedback on implemented innovation, meaningful comparisons, clean reproduction, authentic terminal evidence, numbered prompts and incremental commits. She chose the Reliability Lab as the extension and required precommitted labels, at least 24 cases, unchanged judge thresholds, regression tests, a separate environment and preservation of the historical game and Livnat's prompt record.

**Agent decisions and actions.** Codex wrote the plan and froze 36 submissions across four fictional records and nine categories before measurement. It reused the production scorer, separated claim matching from matched and end-to-end correction decisions, and pinned the model revision. A clean Windows Python 3.11.9 venv installed the locked dependencies after the sandboxed package lookup failed. The lab downloaded the exact public model into a new cache and ran from outside the repository directory.

**Results and lessons.** The baseline passed 20 tests. The clean suite passed 26 with zero skips, including the real embedding test. Both judges scored 94.4% on claim matching. Correction accuracy rose from 25.0% to 37.5%. Strict v2 still accepted 19/24 wrong corrections and rejected one correct paraphrase. Both CSVs, the PNG and environment record reproduced byte-for-byte. Precommitting gold labels makes trade-offs visible without adjusting the test to favor the strict judge. The four shared fictional records limit generalization. The background shell produced genuine text output without a visible terminal screenshot.

**Commits and evidence.** [Plan and frozen labels d53b630](https://github.com/greenlivnat/HW4/commit/d53b630) | [Lab implementation and measured results f74818d](https://github.com/greenlivnat/HW4/commit/f74818d) | [Plan](PLAN.md) | [Lab report](judge-lab/README.md) | [Execution output](judge-lab/verification.txt)

<details>
<summary>Verbatim user prompt for the innovation pass</summary>

````text
# HW4 – Innovation, Reproducibility and Final Enhancement

## Context

I am Liat (liatkaf), working on the Bar-Ilan University
Generative AI course assignment HW4.

Repository: https://github.com/greenlivnat/HW4
Group code: LIATLVNT.

The assignment is already complete and published.
The latest verified version passed 20 automated tests.

Our lecturer's feedback on previous assignments emphasized:

- Original, implemented and verified features beyond
  the basic assignment requirements.
- Explicit comparison between our innovations and
  conventional approaches.
- Reproducibility in an independent environment.
- Clear terminal screenshots showing agents at work.
- Numbered documentation of actual prompts.
- Incremental development and meaningful Git commits.

Apply these lessons to HW4 without requiring any
additional work from Livnat.

## Phase 1 – Planning and preservation

Safely synchronize with origin/main.

Review the existing project and run baseline checks.

Create a concise PLAN.md describing the planned
enhancements, acceptance criteria and verification strategy
before implementing them.

Preserve the original six-turn experiment, scoreboard,
keys, messages, logs, screenshots, historical measurements
and Livnat's prompt documentation.

Do not rerun the original game.

## Phase 2 – Implement an original feature

Create a new standalone feature named:

AI Judge Reliability Lab

The purpose is to evaluate whether the game's automated
judge can reliably distinguish correct from incorrect
claims and corrections.

Implement a reproducible Python benchmark with at least
24 deliberately constructed, clearly labeled test cases.

Include:

- Correct answers.
- Exact copies of incorrect statements.
- Correct paraphrases.
- Incorrect numbers and dates.
- Incorrect names.
- Added or removed negation.
- Reversed cause and effect.
- False accusations.

Use synthetic facts with explicitly defined ground truth,
so the expected results are independently checkable.

Define the expected outcomes before running the benchmark.
Do not tune the judge thresholds against the benchmark
or change expected results to improve the measured scores.

Compare:
1. Original cosine-based judge (v1).
2. Current strict judge (v2).

Reuse the existing scoring implementation.

Generate actual measured results, including:

- Case-by-case expected and actual outcomes.
- Correct and incorrect classifications.
- Accuracy and confusion matrices where applicable.
- False acceptance of incorrect corrections.
- False rejection of correct corrections.
- Results by error category.
- A professional Python-generated comparison chart.

Distinguish claim identification from correction quality.

Save the benchmark fixtures, code, CSV results, graph
and concise analysis in a dedicated judge-lab folder.

Provide a standalone command to reproduce the experiment.

Document limitations and report the actual results even
if the improved judge performs worse on some categories.

Do not claim that the feature is unique across the entire
student cohort, since that cannot be verified.

Keep every Python file within the 150-line limit.

Add regression tests for the new feature.

Create a meaningful technical Git commit.

## Phase 3 – Reproducibility

Test the project in a separate, clean Python environment
without modifying the existing working environment.

- Record the Python version.
- Record the verified dependency versions.
- Document the embedding model and its exact revision
  if available.
- Provide reproducible dependency installation instructions.
- Verify that the real embedding tests are not skipped.
- Verify that the Reliability Lab runs independently.
- Provide a clear, safe verification command.

Do not claim a clean-environment test succeeded unless
it actually ran successfully.

Report any installation or network limitations honestly.

## Phase 4 – Innovation and documentation

Update README.md with a dedicated section:

"What Is Different Here? – Innovation Beyond the Assignment"

Include a comparison table with these columns:

- Conventional approach.
- Our innovation.
- Measured evidence.
- Added value.
- Limitations.

Highlight:
- Independent Codex audit.
- Copy-attack evaluation.
- Strict scoring improvements.
- Independent hash verification.
- Statistical analysis.
- AI Judge Reliability Lab.

Embed the actual benchmark graph directly in the README.

Add genuine terminal screenshots of Codex or verification
activities if a real screenshot can be captured.

Never fabricate screenshots or execution evidence.

Correct outdated README references, including test counts,
repository structure and safe execution instructions.

Update PRD.md, CONTRIBUTION.md, PLAN.md and debate.md
to reflect the additional work accurately.

Clearly distinguish the new benchmark from the historical
six-turn game.

## Phase 5 – Prompt documentation

Update PROMPTS-LIAT.md.

Add this exact prompt as LIAT-04.

Document:
- The lecturer's feedback that motivated it.
- My instructions and acceptance criteria.
- Actual implementation decisions.
- Test results.
- Benchmark findings.
- Lessons learned.
- Relevant commit hashes.

Keep Livnat's PROMPTS.md unchanged.

Create a separate meaningful documentation commit.

## Phase 6 – Final verification and publication

- Run all relevant automated tests.
- Verify the original game results and key hashes.
- Verify that the original 36 mailbox deliveries remain intact.
- Reproduce the new benchmark.
- Verify the generated chart and CSV results.
- Check README links and screenshot references.
- Check all Python files against the 150-line limit.
- Verify contributions from both GitHub accounts.
- Check that no secrets or private credentials are published.

Push completed improvements to the existing public
GitHub repository on main.

Never force-push or overwrite another contributor's work.

## Execution instructions

Work autonomously from start to finish.

Do not ask me questions or require further action from
Livnat.

Use Codex CLI only. Minimize token usage.

Make reasonable assumptions and document them.

Do not introduce unnecessary features or redesign the
existing game.

Do not fabricate evidence, measurements, timestamps,
human judgments or historical prompts.

Report genuine limitations or blockers at the end.

## Final report

Provide:
1. Implemented innovations.
2. Actual benchmark results.
3. Number of tests passed and skipped.
4. Clean-environment verification status.
5. Files created or updated.
6. Commit hashes and GitHub publication status.
7. Remaining limitations.
8. A realistic recommended self-assessment grade.
````

</details>

## LIAT-R01 | Investigation reconstructed from evidence

**Purpose and reconstructed wording.** Recalculate the judge comparison on the archived answers, check disagreements using the existing scorer, and record the numerical values underlying any threshold or tie decision. This is a reconstruction of part of LIAT-01 and Codex's response to the discrepancy.

**Expected deliverables and actual outcome.** The independent checker and a separate invocation of the production scorer both returned 5 for strict copies on r3-a. The unrounded fake-to-truth and fake-to-fake cosines tied in the audit environment. The saved report gives 6 for that turn. The original environment and unrounded values were unavailable, so the historical difference remains unresolved. [Comparison and evidence](verification/liat-review.md#copy-and-strict-judge-comparison)

**Limitations and lesson.** No separate verbatim investigation or preliminary setup prompt was recoverable. The earlier manual verification is described in LIAT-01. The specific standalone instructions, if any, remain unavailable. Record environment details and intermediate similarities alongside aggregate scores in future runs.

## LIAT-F01 | Proposed prompt for a future regression review

**Purpose and proposed text.** "Review how the rules handle a key-hash mismatch and a tie in strict scoring. Use fixtures separate from the archived game. Specify acceptance tests and show how their outputs support the scoring rules. Keep the original evidence intact and ask the referee to adjudicate semantic equivalence."

**Expected deliverables.** A regression plan covering the mismatch award and strict cosine ties, with reproducible fixture evidence and explicit referee decisions.

**Outcome and lesson.** Proposed for future use. The current documentation pass preserved the implementation and archived measurements. [Known gaps](PRD.md#acceptance-and-traceability)
