# Liat's Codex CLI prompt record

**Owner** Liat Kafezider (`liatkaf`). Scope: her independent Catch the Fake audit and the final submission documentation. The two verbatim prompts below were recovered from user-only local Codex history and matched against the corresponding session user messages. The record contains the two scoped prompts and the relevant project evidence.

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

## LIAT-R01 | Investigation reconstructed from evidence

**Purpose and reconstructed wording.** Recalculate the judge comparison on the archived answers, check disagreements using the existing scorer, and record the numerical values underlying any threshold or tie decision. This is a reconstruction of part of LIAT-01 and Codex's response to the discrepancy.

**Expected deliverables and actual outcome.** The independent checker and a separate invocation of the production scorer both returned 5 for strict copies on r3-a. The unrounded fake-to-truth and fake-to-fake cosines tied in the audit environment. The saved report gives 6 for that turn. The original environment and unrounded values were unavailable, so the historical difference remains unresolved. [Comparison and evidence](verification/liat-review.md#copy-and-strict-judge-comparison)

**Limitations and lesson.** No separate verbatim investigation or preliminary setup prompt was recoverable. The earlier manual verification is described in LIAT-01. The specific standalone instructions, if any, remain unavailable. Record environment details and intermediate similarities alongside aggregate scores in future runs.

## LIAT-F01 | Proposed prompt for a future regression review

**Purpose and proposed text.** "Review how the rules handle a key-hash mismatch and a tie in strict scoring. Use fixtures separate from the archived game. Specify acceptance tests and show how their outputs support the scoring rules. Keep the original evidence intact and ask the referee to adjudicate semantic equivalence."

**Expected deliverables.** A regression plan covering the mismatch award and strict cosine ties, with reproducible fixture evidence and explicit referee decisions.

**Outcome and lesson.** Proposed for future use. The current documentation pass preserved the implementation and archived measurements. [Known gaps](PRD.md#acceptance-and-traceability)
