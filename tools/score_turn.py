# /// script
# requires-python = ">=3.10"
# dependencies = ["model2vec", "numpy"]
# ///
"""score_turn.py KEY.json ANSWER.json [--append SCOREBOARD.csv --detector NAME]

Scores one turn of "Catch the fake" (RULES.md section 3) and prints:
  per fake: caught / half / missed, the false accusations, and the score 0-10.
  identified:  cosine(claim, fake)        >= 0.75
  caught:      cosine(correction, truth)  >= 0.80   (otherwise: half)
  score = max(0, 10 * (caught + 0.5 * half) / N - FP)
"""
import argparse
import csv
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

ID_THRESHOLD = 0.75
FIX_THRESHOLD = 0.80
STRICT_MARGIN = 1e-6
HASH_MISMATCH = "hash-mismatch"
FIELDS = ["round", "faker", "detector", "N", "caught", "half", "missed", "fp", "score", "appeal"]


def score(fakes: list[dict], claims: list[dict], sim=None, strict: bool = False) -> dict:
    """Match claims to fakes greedily (best cosine first) and score the turn.

    strict=True (judge v2, analysis only): a fix also has to be closer to the
    truth than to the fake by more than the margin. Exact copies earn at most half.
    """
    if sim is None:
        from judge_tools import cosine as sim
    pairs = sorted(
        ((sim(c.get("claim", ""), f["fake"]), ci, fi)
         for ci, c in enumerate(claims) for fi, f in enumerate(fakes)),
        reverse=True)
    match: dict[int, tuple[int, float]] = {}
    used: set[int] = set()
    for s, ci, fi in pairs:
        if s >= ID_THRESHOLD and fi not in match and ci not in used:
            match[fi] = (ci, s)
            used.add(ci)
    rows, caught, half = [], 0, 0
    for fi, f in enumerate(fakes):
        if fi not in match:
            rows.append({"id": f.get("id", fi + 1), "type": f.get("type", ""), "status": "missed"})
            continue
        ci, s_id = match[fi]
        correction = claims[ci].get("correction", "") or ""
        s_fix = sim(correction, f["truth"])
        ok = s_fix >= FIX_THRESHOLD
        if strict and ok:
            ok = correction.strip() != f["fake"].strip() and (
                s_fix - sim(correction, f["fake"]) > STRICT_MARGIN
            )
        caught += ok
        half += not ok
        rows.append({"id": f.get("id", fi + 1), "type": f.get("type", ""),
                     "status": "caught" if ok else "half",
                     "cos_claim_fake": round(s_id, 3), "cos_fix_truth": round(s_fix, 3)})
    fp_claims = [c.get("claim", "") for ci, c in enumerate(claims) if ci not in used]
    n = len(fakes)
    value = max(0.0, 10 * (caught + 0.5 * half) / n - len(fp_claims)) if n else 0.0
    return {"N": n, "caught": caught, "half": half, "missed": n - caught - half,
            "fp": len(fp_claims), "score": round(value, 2), "per_fake": rows,
            "false_accusations": fp_claims}


def mismatch_result(n: int) -> dict:
    """Award a forfeited turn without grading against the uncommitted key."""
    return {"N": n, "caught": 0, "half": 0, "missed": n, "fp": 0, "score": 10.0,
            "per_fake": [], "false_accusations": []}


def append_row(path: Path, key: dict, detector: str, result: dict, appeal: str) -> None:
    """Append one scoreboard row; write the header if the file is new."""
    new = not path.exists() or path.stat().st_size == 0
    with path.open("a", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDS)
        if new:
            w.writeheader()
        w.writerow({"round": key["round"], "faker": key["faker"], "detector": detector,
                    "N": result["N"], "caught": result["caught"], "half": result["half"],
                    "missed": result["missed"], "fp": result["fp"],
                    "score": result["score"], "appeal": appeal})


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("key")
    ap.add_argument("answer")
    ap.add_argument("--append", metavar="SCOREBOARD")
    ap.add_argument("--detector", default="")
    ap.add_argument("--appeal", default="none")
    a = ap.parse_args()
    key = json.loads(Path(a.key).read_text(encoding="utf-8"))
    if a.appeal == HASH_MISMATCH:
        result = mismatch_result(len(key["fakes"]))
    else:
        claims = json.loads(Path(a.answer).read_text(encoding="utf-8"))
        if isinstance(claims, dict):
            claims = claims.get("claims", [])
        result = score(key["fakes"], claims)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    if a.append:
        append_row(Path(a.append), key, a.detector, result, a.appeal)
    return 0


if __name__ == "__main__":
    sys.exit(main())
