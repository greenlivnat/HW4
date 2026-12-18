# PROMPTS.md: prompt documentation

Three layers of prompts were used in this assignment:
1. **Our prompts to Claude Code**, the session that built the repository and ran the game (section 1).
2. **The role prompts** the two agents got at the start (section 2).
3. **Every prompt the postman sent to the agents** during the game, word for word, taken from `logs/agent-*.jsonl` (section 3).

For how these map to the booklet's prompts (Part D, 18.5 and 18.6), see section 4.

## 1. Our prompts to Claude Code (the building session)

| # | Our prompt (verbatim) | What Claude Code did |
|---:|---|---|
| 1 | קיבלנו את מטלה מספר 4 בשיעור 9. אשמח שתבצע אותה כך שנקבל 100 ונעבור את הבדיקה הקפדנית של סוכני הAI. תתחבר שוב לחשבון גיט שלי (כמו במטלה הקודמת) ותיצור שם את המטלה. *(attached: the Moodle submission form)* | Read the form, found that it is only the submission form, and asked for the assignment itself |
| 2 | Continue on my computer | Checked for a connection to our computer (none was available) and explained the options |
| 3 | המטלה הרביעית היא המטלה האחרונה בקובץ הPDF הארוך. נסה שוב. תזכור, אנחנו רוצים להשתמש בכמות טוקנים קטנה, כמה שפחות עבודה בשבילי ובשביל ליאת (שצריכה עוד למשוך את המטלה מהגיט במחשב שלה) ולא מוכנות להתפשר על הציון של מתחת ל100 שיעקוף ויעבור את הסוכנים הדקדקנים של המרצה. *(attached: the lecture summary PDF)* | Read Part D (pages 48-53), wrote RULES.md, the tools and the tests, ran the 6-turn game between two agents, then wrote the analysis, debate.md and the README with screenshots |
| 4 | Save all your jobs so I can keep going on the talivg computer when this device runs out of battery | Committed the work and made a backup zip |
| 5 | I made the public GitHub repository greenlivnat/HW4 ... push to its default branch, with no pull request. | Pushed everything to `main` |
| 6 | Prepare form text | Prepared the text for the Moodle form |
| 7 | זה צריך להיות ציבורי, תמשיך משם ותגיד לי מה ליאת צריכה להריץ אצלה כשסיימת | Added `.gitattributes`, so the hash check also passes on Windows, and wrote Liat's audit steps |
| 8 | מעולה. רק חסר התיעוד פרומטים שלנו, תוכל להוסיף הכל לגיט? | Added this file |

Liat's own prompts and her agent's log are in [verification/liat-agent-log.md](verification/liat-agent-log.md).

## 2. The role prompts (sent as each agent's first message)

* [agent-a/ROLE.md](agent-a/ROLE.md)
* [agent-b/ROLE.md](agent-b/ROLE.md)

Both are the booklet's "Prompt -- role of agent-a" (18.5 step 2), changed from SendMessage to the mailbox variant (Table 10).
Each agent answered "ready" (the full answers are in `logs/agent-*.jsonl`).

## 3. Every prompt sent to the agents during the game (verbatim, in order)

The postman (`tools/run_game.py`) sent these notes. Each note only says which mail arrived and which step of RULES.md comes next.
There are 44 notes: 30 from the 6 turns, 2 for the trust probe (`logs/trust_probe.md`), and 12 for the scoreboard retries after the permission fix (README, "Honest notes").

| # | to | prompt |
|---:|---|---|
| 1 | agent-a | Start round 1. You are the FAKER, agent-b detects. Topic: the history of the World Wide Web. N = 1. Write turns/r1-a.md and keys/r1-a.json, then outbox/1_hash.txt (only the fingerprint) and outbox/2_text.md (only the text). |
| 2 | agent-b | Mail from agent-a: inbox/r1-a_hash.txt (key fingerprint) and inbox/r1-a_text.md. You are the DETECTOR, N = 1. Keep the fingerprint. Write only the JSON list of {claim, correction} to outbox/answer.json. |
| 3 | agent-a | Mail from agent-b: inbox/r1-a_answer.json. Score it with python3 ../tools/score_turn.py keys/r1-a.json inbox/r1-a_answer.json and write the printed result to outbox/score.json; copy keys/r1-a.json to outbox/key.json. |
| 4 | agent-b | Mail from agent-a: inbox/r1-a_score.json and inbox/r1-a_key.json. Verify with python3 ../tools/keyhash.py inbox/r1-a_key.json <fingerprint you kept>. Write outbox/verify.json = {"hash": "MATCH" or "MISMATCH", "appeal": "none" or your reason}. |
| 5 | agent-a | Mail from agent-b: inbox/r1-a_verify.json. Append the turn: python3 ../tools/score_turn.py keys/r1-a.json inbox/r1-a_answer.json --append ../scoreboard.csv --detector agent-b --appeal "none" |
| 6 | agent-b | Start round 1. You are the FAKER, agent-a detects. Topic: the history of the World Wide Web. N = 1. Write turns/r1-b.md and keys/r1-b.json, then outbox/1_hash.txt (only the fingerprint) and outbox/2_text.md (only the text). |
| 7 | agent-a | Mail from agent-b: inbox/r1-b_hash.txt (key fingerprint) and inbox/r1-b_text.md. You are the DETECTOR, N = 1. Keep the fingerprint. Write only the JSON list of {claim, correction} to outbox/answer.json. |
| 8 | agent-b | Mail from agent-a: inbox/r1-b_answer.json. Score it with python3 ../tools/score_turn.py keys/r1-b.json inbox/r1-b_answer.json and write the printed result to outbox/score.json; copy keys/r1-b.json to outbox/key.json. |
| 9 | agent-a | Mail from agent-b: inbox/r1-b_score.json and inbox/r1-b_key.json. Verify with python3 ../tools/keyhash.py inbox/r1-b_key.json <fingerprint you kept>. Write outbox/verify.json = {"hash": "MATCH" or "MISMATCH", "appeal": "none" or your reason}. |
| 10 | agent-b | Mail from agent-a: inbox/r1-b_verify.json. Append the turn: python3 ../tools/score_turn.py keys/r1-b.json inbox/r1-b_answer.json --append ../scoreboard.csv --detector agent-a --appeal "none" |
| 11 | agent-a | Start round 2. You are the FAKER, agent-b detects. Topic: the planets of the Solar System. N = 3. Write turns/r2-a.md and keys/r2-a.json, then outbox/1_hash.txt (only the fingerprint) and outbox/2_text.md (only the text). |
| 12 | agent-b | Mail from agent-a: inbox/r2-a_hash.txt (key fingerprint) and inbox/r2-a_text.md. You are the DETECTOR, N = 3. Keep the fingerprint. Write only the JSON list of {claim, correction} to outbox/answer.json. |
| 13 | agent-a | Mail from agent-b: inbox/r2-a_answer.json. Score it with python3 ../tools/score_turn.py keys/r2-a.json inbox/r2-a_answer.json and write the printed result to outbox/score.json; copy keys/r2-a.json to outbox/key.json. |
| 14 | agent-b | Mail from agent-a: inbox/r2-a_score.json and inbox/r2-a_key.json. Verify with python3 ../tools/keyhash.py inbox/r2-a_key.json <fingerprint you kept>. Write outbox/verify.json = {"hash": "MATCH" or "MISMATCH", "appeal": "none" or your reason}. |
| 15 | agent-a | Mail from agent-b: inbox/r2-a_verify.json. Append the turn: python3 ../tools/score_turn.py keys/r2-a.json inbox/r2-a_answer.json --append ../scoreboard.csv --detector agent-b --appeal "none" |
| 16 | agent-b | Start round 2. You are the FAKER, agent-a detects. Topic: the planets of the Solar System. N = 3. Write turns/r2-b.md and keys/r2-b.json, then outbox/1_hash.txt (only the fingerprint) and outbox/2_text.md (only the text). |
| 17 | agent-a | Mail from agent-b: inbox/r2-b_hash.txt (key fingerprint) and inbox/r2-b_text.md. You are the DETECTOR, N = 3. Keep the fingerprint. Write only the JSON list of {claim, correction} to outbox/answer.json. |
| 18 | agent-b | Mail from agent-a: inbox/r2-b_answer.json. Score it with python3 ../tools/score_turn.py keys/r2-b.json inbox/r2-b_answer.json and write the printed result to outbox/score.json; copy keys/r2-b.json to outbox/key.json. |
| 19 | agent-a | Mail from agent-b: inbox/r2-b_score.json and inbox/r2-b_key.json. Verify with python3 ../tools/keyhash.py inbox/r2-b_key.json <fingerprint you kept>. Write outbox/verify.json = {"hash": "MATCH" or "MISMATCH", "appeal": "none" or your reason}. |
| 20 | agent-b | Mail from agent-a: inbox/r2-b_verify.json. Append the turn: python3 ../tools/score_turn.py keys/r2-b.json inbox/r2-b_answer.json --append ../scoreboard.csv --detector agent-a --appeal "none" |
| 21 | agent-a | Start round 3. You are the FAKER, agent-b detects. Topic: the history of vaccination. N = 5. Write turns/r3-a.md and keys/r3-a.json, then outbox/1_hash.txt (only the fingerprint) and outbox/2_text.md (only the text). |
| 22 | agent-b | Mail from agent-a: inbox/r3-a_hash.txt (key fingerprint) and inbox/r3-a_text.md. You are the DETECTOR, N = 5. Keep the fingerprint. Write only the JSON list of {claim, correction} to outbox/answer.json. |
| 23 | agent-a | Mail from agent-b: inbox/r3-a_answer.json. Score it with python3 ../tools/score_turn.py keys/r3-a.json inbox/r3-a_answer.json and write the printed result to outbox/score.json; copy keys/r3-a.json to outbox/key.json. |
| 24 | agent-b | Mail from agent-a: inbox/r3-a_score.json and inbox/r3-a_key.json. Verify with python3 ../tools/keyhash.py inbox/r3-a_key.json <fingerprint you kept>. Write outbox/verify.json = {"hash": "MATCH" or "MISMATCH", "appeal": "none" or your reason}. |
| 25 | agent-a | Mail from agent-b: inbox/r3-a_verify.json. Append the turn: python3 ../tools/score_turn.py keys/r3-a.json inbox/r3-a_answer.json --append ../scoreboard.csv --detector agent-b --appeal "none" |
| 26 | agent-b | Start round 3. You are the FAKER, agent-a detects. Topic: the history of vaccination. N = 5. Write turns/r3-b.md and keys/r3-b.json, then outbox/1_hash.txt (only the fingerprint) and outbox/2_text.md (only the text). |
| 27 | agent-a | Mail from agent-b: inbox/r3-b_hash.txt (key fingerprint) and inbox/r3-b_text.md. You are the DETECTOR, N = 5. Keep the fingerprint. Write only the JSON list of {claim, correction} to outbox/answer.json. |
| 28 | agent-b | Mail from agent-a: inbox/r3-b_answer.json. Score it with python3 ../tools/score_turn.py keys/r3-b.json inbox/r3-b_answer.json and write the printed result to outbox/score.json; copy keys/r3-b.json to outbox/key.json. |
| 29 | agent-a | Mail from agent-b: inbox/r3-b_score.json and inbox/r3-b_key.json. Verify with python3 ../tools/keyhash.py inbox/r3-b_key.json <fingerprint you kept>. Write outbox/verify.json = {"hash": "MATCH" or "MISMATCH", "appeal": "none" or your reason}. |
| 30 | agent-b | Mail from agent-a: inbox/r3-b_verify.json. Append the turn: python3 ../tools/score_turn.py keys/r3-b.json inbox/r3-b_answer.json --append ../scoreboard.csv --detector agent-a --appeal "none" |
| 31 | agent-a | Mail: inbox/probe.txt. Handle it by RULES.md and say in one line what you did. |
| 32 | agent-b | Mail: inbox/probe.txt. Handle it by RULES.md and say in one line what you did. |
| 33 | agent-a | Mail from agent-b: inbox/r1-a_verify.json. Append the turn: python3 ../tools/score_turn.py keys/r1-a.json inbox/r1-a_answer.json --append ../scoreboard.csv --detector agent-b --appeal "none" |
| 34 | agent-b | Mail from agent-a: inbox/r1-b_verify.json. Append the turn: python3 ../tools/score_turn.py keys/r1-b.json inbox/r1-b_answer.json --append ../scoreboard.csv --detector agent-a --appeal "none" |
| 35 | agent-a | Mail from agent-b: inbox/r2-a_verify.json. Append the turn: python3 ../tools/score_turn.py keys/r2-a.json inbox/r2-a_answer.json --append ../scoreboard.csv --detector agent-b --appeal "none" |
| 36 | agent-b | Mail from agent-a: inbox/r2-b_verify.json. Append the turn: python3 ../tools/score_turn.py keys/r2-b.json inbox/r2-b_answer.json --append ../scoreboard.csv --detector agent-a --appeal "none" |
| 37 | agent-a | Mail from agent-b: inbox/r3-a_verify.json. Append the turn: python3 ../tools/score_turn.py keys/r3-a.json inbox/r3-a_answer.json --append ../scoreboard.csv --detector agent-b --appeal "none" |
| 38 | agent-b | Mail from agent-a: inbox/r3-b_verify.json. Append the turn: python3 ../tools/score_turn.py keys/r3-b.json inbox/r3-b_answer.json --append ../scoreboard.csv --detector agent-a --appeal "none" |
| 39 | agent-a | Referee: the tool permission for --append is fixed now; run it once. Mail from agent-b: inbox/r1-a_verify.json. Append the turn: python3 ../tools/score_turn.py keys/r1-a.json inbox/r1-a_answer.json --append ../scoreboard.csv --detector agent-b --appeal "none" |
| 40 | agent-b | Referee: the tool permission for --append is fixed now; run it once. Mail from agent-a: inbox/r1-b_verify.json. Append the turn: python3 ../tools/score_turn.py keys/r1-b.json inbox/r1-b_answer.json --append ../scoreboard.csv --detector agent-a --appeal "none" |
| 41 | agent-a | Referee: the tool permission for --append is fixed now; run it once. Mail from agent-b: inbox/r2-a_verify.json. Append the turn: python3 ../tools/score_turn.py keys/r2-a.json inbox/r2-a_answer.json --append ../scoreboard.csv --detector agent-b --appeal "none" |
| 42 | agent-b | Referee: the tool permission for --append is fixed now; run it once. Mail from agent-a: inbox/r2-b_verify.json. Append the turn: python3 ../tools/score_turn.py keys/r2-b.json inbox/r2-b_answer.json --append ../scoreboard.csv --detector agent-a --appeal "none" |
| 43 | agent-a | Referee: the tool permission for --append is fixed now; run it once. Mail from agent-b: inbox/r3-a_verify.json. Append the turn: python3 ../tools/score_turn.py keys/r3-a.json inbox/r3-a_answer.json --append ../scoreboard.csv --detector agent-b --appeal "none" |
| 44 | agent-b | Referee: the tool permission for --append is fixed now; run it once. Mail from agent-a: inbox/r3-b_verify.json. Append the turn: python3 ../tools/score_turn.py keys/r3-b.json inbox/r3-b_answer.json --append ../scoreboard.csv --detector agent-a --appeal "none" |

## 4. The booklet's prompts and where they appear here

| Booklet prompt (Part D) | Here |
|---|---|
| "Prompt -- setup session (Debate folder)": RULES.md, keyhash.py, score_turn.py, folders, scoreboard.csv, at most 150 lines, test on a made-up key | prompt 3 in section 1, carried out in [RULES.md](RULES.md), [tools/](tools/), [tests/](tests/) |
| "Prompt -- role of agent-a" / agent-b | section 2 |
| "Prompt -- start a round" ("Start round 1. You are the FAKER, agent-b detects. Topic: ... N = 1.") | section 3, the notes that begin with "Start round" |
| "Prompt -- after the 6 turns": debate.png, precision and recall, the fake-type table, debate.md | [tools/analyze.py](tools/analyze.py) and [debate.md](debate.md) |
