"""Regressions for forensic scoring corrections and the standings rule."""

import csv
import hashlib
import subprocess
import sys
from pathlib import Path

import pytest

TOOLS = Path(__file__).resolve().parents[1] / "tools"
sys.path.insert(0, str(TOOLS))

import run_game
from score_turn import score
from standings import game_result


@pytest.mark.parametrize("append_only", [False, True])
def test_mailbox_mismatch_awards_ten_without_trusting_the_verdict(tmp_path, monkeypatch, append_only):
    monkeypatch.setattr(run_game, "ROOT", tmp_path)
    log = tmp_path / "logs"
    log.mkdir()
    monkeypatch.setattr(run_game, "LOG", log)
    monkeypatch.setattr(run_game, "SESSIONS", {})
    for agent in ("agent-a", "agent-b"):
        (tmp_path / agent / "inbox").mkdir(parents=True)
        (log / f"{agent}.jsonl").write_text('{"session_id":"fixture"}\n', encoding="utf-8")
    fingerprint = hashlib.sha256(b"original key").hexdigest()
    detector = tmp_path / "agent-b" / "inbox"
    (detector / "r1-a_key.json").write_bytes(b"changed byte sequence")
    (detector / "r1-a_hash.txt").write_text(fingerprint, encoding="utf-8")
    (tmp_path / "agent-a/inbox/r1-a_verify.json").write_text('{"hash":"MATCH","appeal":"none"}', encoding="utf-8")

    if append_only:
        append_turn = run_game.append_turn
        def append_first(rnd, n, faker, det, mismatch, pre=""):
            if (rnd, faker) == (1, "agent-a"):
                append_turn(rnd, n, faker, det, mismatch, pre)
        for rnd, _, _ in run_game.ROUNDS:
            for faker, det in (("a", "b"), ("b", "a")):
                inbox = tmp_path / f"agent-{det}" / "inbox"
                (inbox / f"r{rnd}-{faker}_hash.txt").write_text(fingerprint, encoding="utf-8")
                (inbox / f"r{rnd}-{faker}_key.json").write_bytes(b"changed byte sequence")
        monkeypatch.setattr(run_game, "append_turn", append_first)
        monkeypatch.setattr(run_game, "wake", lambda *_: pytest.fail("Mismatch must be awarded by the runner"))
        run_game.append_only()
    else:
        notes = []
        monkeypatch.setattr(run_game, "wake", lambda *args: notes.append(args))
        payloads = {"1_hash.txt": fingerprint.encode("ascii"), "key.json": b"changed byte sequence"}
        monkeypatch.setattr(run_game, "deliver", lambda src, name, dst, new, rnd: payloads.get(name, b""))
        run_game.play_turn(1, "fixture", 1, "agent-a", "agent-b")
        assert len(notes) == 4

    with (tmp_path / "scoreboard.csv").open(newline="", encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream))
    assert rows == [{"round": "1", "faker": "agent-a", "detector": "agent-b", "N": "1",
                     "caught": "0", "half": "0", "missed": "1", "fp": "0", "score": "10.0",
                     "appeal": "hash-mismatch"}]
    assert (tmp_path / "appeals.md").read_text(encoding="utf-8") == "- Round 1, agent-b vs agent-a: hash-mismatch\n"


def test_explicit_mismatch_cli_does_not_grade_the_answer(tmp_path):
    key = tmp_path / "key.json"
    key.write_text('{"round":1,"faker":"agent-a","fakes":[{}]}', encoding="utf-8")
    board = tmp_path / "board.csv"
    command = [sys.executable, str(TOOLS / "score_turn.py"), str(key), str(tmp_path / "unused.json"),
               "--append", str(board), "--detector", "agent-b", "--appeal", "hash-mismatch"]
    subprocess.run(command, check=True, capture_output=True, text=True)
    with board.open(newline="", encoding="utf-8") as stream:
        row = next(csv.DictReader(stream))
    assert (row["score"], row["fp"], row["appeal"]) == ("10.0", "0", "hash-mismatch")


@pytest.mark.parametrize(
    ("fix", "truth_similarity", "fake_similarity", "expected"),
    [("paraphrase", 0.9, 0.9, 5), ("paraphrase", 0.9000001, 0.9, 5),
     ("paraphrase", 0.901, 0.9, 10), ("fake", 1.000002, 1.0, 5)],
)
def test_strict_judge_rejects_ties_roundoff_and_exact_copies(fix, truth_similarity, fake_similarity, expected):
    def similarity(first, second):
        if second == "truth":
            return truth_similarity
        if first == "fake" and fix != "fake":
            return 1.0
        return fake_similarity

    fakes = [{"fake": "fake", "truth": "truth"}]
    claims = [{"claim": "fake", "correction": fix}]
    assert score(fakes, claims, sim=similarity)["score"] == 10
    assert score(fakes, claims, sim=similarity, strict=True)["score"] == expected


@pytest.mark.parametrize(
    ("other_score", "other_fp", "expected"),
    [("0.29", 0, "Winner: agent-a"), ("0.30", 0, "Winner: agent-b"), ("0.30", 1, "Tie:")],
)
def test_standings_use_decimal_total_then_total_false_accusations(tmp_path, other_score, other_fp, expected):
    board = tmp_path / "board.csv"
    board.write_text(f"detector,score,fp\nagent-a,0.1,0\nagent-b,{other_score},{other_fp}\nagent-a,0.2,1\n",
                     encoding="utf-8")
    assert game_result(board).startswith(expected)


def test_matching_reveal_delegates_normal_scoring(tmp_path, monkeypatch):
    monkeypatch.setattr(run_game, "ROOT", tmp_path)
    inbox = tmp_path / "agent-a" / "inbox"
    inbox.mkdir(parents=True)
    (inbox / "r1-a_verify.json").write_text('{"hash":"MATCH","appeal":"none"}', encoding="utf-8")
    calls = []
    monkeypatch.setattr(run_game, "wake", lambda *args: calls.append(args))
    run_game.append_turn(1, 1, "agent-a", "agent-b", mismatch=False)
    assert len(calls) == 1
    faker, command = calls[0]
    assert faker == "agent-a" and '--detector agent-b --appeal "none"' in command
    assert not (tmp_path / "appeals.md").exists()
    assert not (tmp_path / "scoreboard.csv").exists()
