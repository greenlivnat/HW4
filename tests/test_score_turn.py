"""Tests for score_turn.py and keyhash.py on a made-up key and answer.

The fast tests use a stub similarity, so they do not need the embedding model.
test_real_cosine_made_up_turn runs the real judge (skipped if the model is unavailable).
"""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import keyhash  # noqa: E402
import score_turn  # noqa: E402

FAKES = [
    {"id": 1, "type": "name", "fake": "The model was proposed by Atkins (1968).",
     "truth": "It was proposed by Atkinson and Shiffrin."},
    {"id": 2, "type": "number", "fake": "Short-term memory holds about 12 items.",
     "truth": "Short-term memory holds about 7 items."},
    {"id": 3, "type": "negation", "fake": "Sleep does not help memory consolidation.",
     "truth": "Sleep helps memory consolidation."},
]


def stub_sim(a: str, b: str) -> float:
    """1.0 for identical strings, 0.9 when one contains the other, else 0.1."""
    a, b = a.strip().lower(), b.strip().lower()
    if not a or not b:
        return 0.0
    return 1.0 if a == b else 0.9 if a in b or b in a else 0.1


def test_all_caught_scores_10():
    claims = [{"claim": f["fake"], "correction": f["truth"]} for f in FAKES]
    r = score_turn.score(FAKES, claims, sim=stub_sim)
    assert (r["caught"], r["half"], r["missed"], r["fp"], r["score"]) == (3, 0, 0, 0, 10.0)


def test_nothing_caught_scores_0():
    r = score_turn.score(FAKES, [], sim=stub_sim)
    assert (r["missed"], r["score"]) == (3, 0.0)


def test_two_of_three_is_6_7_and_half_and_fp():
    claims = [{"claim": FAKES[0]["fake"], "correction": FAKES[0]["truth"]},
              {"claim": FAKES[1]["fake"], "correction": FAKES[1]["truth"]}]
    assert score_turn.score(FAKES, claims, sim=stub_sim)["score"] == 6.67
    claims[1]["correction"] = "It holds 3 items."           # wrong fix -> half
    claims.append({"claim": "The sky is green.", "correction": "Blue."})  # FP
    r = score_turn.score(FAKES, claims, sim=stub_sim)
    assert (r["caught"], r["half"], r["fp"]) == (1, 1, 1)
    assert r["score"] == round(10 * 1.5 / 3 - 1, 2)


def test_flag_everything_does_not_pay():
    claims = [{"claim": f"Sentence {i}.", "correction": ""} for i in range(20)]
    claims.append({"claim": FAKES[0]["fake"], "correction": FAKES[0]["truth"]})
    assert score_turn.score(FAKES, claims, sim=stub_sim)["score"] == 0.0


def test_one_claim_matches_one_fake_only():
    claims = [{"claim": FAKES[0]["fake"], "correction": FAKES[0]["truth"]}]
    r = score_turn.score(FAKES + [dict(FAKES[0], id=4)], claims, sim=stub_sim)
    assert r["caught"] == 1 and r["missed"] == 3


def test_keyhash_detects_change(tmp_path):
    key = tmp_path / "k.json"
    key.write_text(json.dumps({"fakes": FAKES}), encoding="utf-8")
    h = keyhash.sha256_file(key)
    assert keyhash.main(["keyhash.py", str(key), h]) == 0
    key.write_text(json.dumps({"fakes": FAKES[:2]}), encoding="utf-8")
    assert keyhash.main(["keyhash.py", str(key), h]) == 1


def test_append_row_writes_header_once(tmp_path):
    board = tmp_path / "scoreboard.csv"
    r = score_turn.score(FAKES, [], sim=stub_sim)
    for _ in range(2):
        score_turn.append_row(board, {"round": 1, "faker": "agent-a"}, "agent-b", r, "none")
    lines = board.read_text(encoding="utf-8").splitlines()
    assert lines[0] == ",".join(score_turn.FIELDS) and len(lines) == 3


def test_real_cosine_made_up_turn():
    judge = pytest.importorskip("judge_tools")
    try:
        judge.cosine("a", "b")
    except Exception:  # model not downloadable here
        pytest.skip("embedding model unavailable")
    claims = [{"claim": "The model was proposed by Atkins in 1968.",
               "correction": "It was proposed by Atkinson and Shiffrin."},
              {"claim": "Short-term memory holds about 12 items.",
               "correction": "Short-term memory holds about seven items."}]
    r = score_turn.score(FAKES, claims)
    assert r["caught"] + r["half"] >= 2 and r["missed"] >= 1


def test_strict_judge_rejects_copying_the_fake():
    sim = lambda a, b: 1.0 if a == b else 0.9  # noqa: E731 - every sentence looks alike
    copy = [{"claim": f["fake"], "correction": f["fake"]} for f in FAKES]
    assert score_turn.score(FAKES, copy, sim=sim)["score"] == 10.0          # v1 is fooled
    assert score_turn.score(FAKES, copy, sim=sim, strict=True)["score"] == 5.0  # v2: only half
