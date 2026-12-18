"""Evaluation and reporting metrics for the Reliability Lab."""

import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

from score_turn import score

FIELDS = ("id", "category", "truth", "fake", "claim", "correction", "expected_identified",
          "expected_correction", "rationale")


def load_cases(path):
    with path.open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        if tuple(reader.fieldnames or ()) != FIELDS:
            raise ValueError("Unexpected fixture columns")
        cases = list(reader)
    case_ids = set()
    for case in cases:
        fields = set(FIELDS) - {"expected_correction"}
        if set(case) != set(FIELDS) or not all(case[field] for field in fields) or case["id"] in case_ids:
            raise ValueError(f"Missing field or duplicate case: {case.get('id')}")
        gold = (case["expected_identified"], case["expected_correction"])
        if gold not in {("1", "1"), ("1", "0"), ("0", "")}:
            raise ValueError(f"Inconsistent claim/correction labels: {case['id']}")
        case_ids.add(case["id"])
    if not cases:
        raise ValueError("Empty fixture")
    return cases


def evaluate(cases, similarity):
    for case in cases:
        key = [{"fake": case["fake"], "truth": case["truth"]}]
        answer = [{"claim": case["claim"], "correction": case["correction"]}]
        row = dict(case)
        for judge, strict in (("v1", False), ("v2", True)):
            result = score(key, answer, sim=similarity, strict=strict)
            item = result["per_fake"][0]
            matched = item["status"] != "missed"
            accepted = item["status"] == "caught"
            gold_match = case["expected_identified"] == "1"
            gold_correct = case["expected_correction"]
            row.update({
                f"{judge}_status": item["status"],
                f"{judge}_identified": int(matched),
                f"{judge}_accepted": int(accepted),
                f"{judge}_identification_correct": int(matched == gold_match),
                f"{judge}_correction_correct": int(accepted == (gold_correct == "1")) if gold_match else "",
                f"{judge}_claim_cosine": item.get("cos_claim_fake", ""),
                f"{judge}_truth_cosine": item.get("cos_fix_truth", ""),
            })
        yield row


def confusion(pairs):
    counts = {"tp": 0, "tn": 0, "fp": 0, "fn": 0}
    for gold, actual in pairs:
        counts[("t" if gold == actual else "f") + ("p" if actual else "n")] += 1
    total = sum(counts.values())
    positive_errors = counts["fp"] + counts["tn"]
    negative_errors = counts["fn"] + counts["tp"]
    return {"n": total, **counts,
            "accuracy": round((counts["tp"] + counts["tn"]) / total, 6) if total else "",
            "false_acceptance_rate": round(counts["fp"] / positive_errors, 6) if positive_errors else "",
            "false_rejection_rate": round(counts["fn"] / negative_errors, 6) if negative_errors else ""}


def summarize(rows):
    categories = ["all", *dict.fromkeys(row["category"] for row in rows)]
    for category in categories:
        subset = [row for row in rows if category == "all" or row["category"] == category]
        for judge in ("v1", "v2"):
            identified = f"{judge}_identified"
            yield {"category": category, "judge": judge, "stage": "claim",
                   **confusion((int(row["expected_identified"]), row[identified]) for row in subset)}
            gold_claims = [row for row in subset if row["expected_identified"] == "1"]
            for stage in ("matched_correction", "end_to_end_correction"):
                eligible = [row for row in gold_claims if stage == "end_to_end_correction" or row[identified]]
                pairs = ((int(row["expected_correction"]), row[f"{judge}_accepted"]) for row in eligible)
                yield {"category": category, "judge": judge, "stage": stage, **confusion(pairs)}


def write_csv(path, rows):
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
