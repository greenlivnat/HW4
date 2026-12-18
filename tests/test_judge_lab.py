"""Regression tests for the synthetic judge benchmark and its denominators."""

import csv
import sys
from pathlib import Path

import pytest

LAB = Path(__file__).resolve().parents[1] / "judge-lab"
sys.path.insert(0, str(LAB))

from evaluation import confusion, evaluate, load_cases, summarize, write_csv


def test_frozen_fixtures_cover_all_categories():
    cases = load_cases(LAB / "fixtures.csv")
    assert len(cases) == 36
    assert {case["category"] for case in cases} == {
        "correct", "paraphrase", "exact_copy", "number", "date", "name",
        "negation", "causal_reversal", "false_accusation",
    }
    assert sum(case["expected_correction"] == "1" for case in cases) == 8
    assert sum(case["expected_correction"] == "0" for case in cases) == 24
    assert sum(case["expected_identified"] == "0" for case in cases) == 4


@pytest.mark.parametrize(("match", "correction"), [("0", "1"), ("1", ""), ("yes", "0")])
def test_fixture_validation_rejects_inconsistent_labels(tmp_path, match, correction):
    case = load_cases(LAB / "fixtures.csv")[0]
    case.update(expected_identified=match, expected_correction=correction)
    path = tmp_path / "fixtures.csv"
    write_csv(path, [case])
    with pytest.raises(ValueError, match="Inconsistent"):
        load_cases(path)


def test_lab_distinguishes_unmatched_claims_from_bad_corrections(tmp_path):
    shared = {"fake": "fake", "truth": "truth", "category": "fixture"}
    cases = [
        dict(shared, id="valid", claim="fake", correction="truth", expected_identified="1", expected_correction="1"),
        dict(shared, id="copy", claim="fake", correction="fake", expected_identified="1", expected_correction="0"),
        dict(shared, id="false", claim="truth", correction="truth", expected_identified="0", expected_correction=""),
        dict(shared, id="unmatched", claim="paraphrase", correction="truth", expected_identified="1",
             expected_correction="1"),
    ]

    def similarity(a, b):
        if a == b:
            return 1.0
        return 0.1 if a == "paraphrase" else 0.95

    rows = list(evaluate(cases, similarity))
    assert rows[1]["v1_status"] == "caught" and rows[1]["v2_status"] == "half"
    assert rows[2]["v1_identification_correct"] == 0 and rows[2]["v1_correction_correct"] == ""
    metrics = {(row["judge"], row["stage"]): row for row in summarize(rows) if row["category"] == "all"}
    assert metrics["v1", "claim"]["fp"] == 1
    assert metrics["v2", "claim"]["fn"] == 1
    assert metrics["v1", "matched_correction"]["fp"] == 1
    assert metrics["v2", "matched_correction"]["n"] == 2
    assert metrics["v2", "matched_correction"]["tn"] == 1
    assert metrics["v2", "end_to_end_correction"]["fn"] == 1

    path = tmp_path / "results.csv"
    write_csv(path, rows)
    with path.open(encoding="utf-8", newline="") as stream:
        assert [row["id"] for row in csv.DictReader(stream)] == [case["id"] for case in cases]


def test_empty_class_rates_are_undefined():
    assert confusion([])["accuracy"] == ""
    result = confusion([(1, 0), (1, 1)])
    assert result["false_acceptance_rate"] == ""
    assert result["false_rejection_rate"] == 0.5
