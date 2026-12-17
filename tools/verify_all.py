# /// script
# requires-python = ">=3.10"
# dependencies = ["model2vec", "numpy"]
# ///
"""verify_all.py NAME - an independent audit of the whole game by one partner.

For every turn it checks that
  1. the key file hashes to the fingerprint that was delivered BEFORE the text
     (taken from the postman log logs/messages.jsonl),
  2. the fingerprint was delivered before the text (timestamps and log order),
  3. re-scoring the detector's answer gives the score in scoreboard.csv.
Writes verification/NAME.md and exits 1 if anything fails.
"""
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from keyhash import sha256_file  # noqa: E402
from score_turn import score  # noqa: E402


def main(name: str) -> int:
    log = [json.loads(x) for x in (ROOT / "logs" / "messages.jsonl").read_text(encoding="utf-8").splitlines()]
    board = list(csv.DictReader((ROOT / "scoreboard.csv").open(encoding="utf-8")))
    lines = [f"# Audit by {name}", "", "| turn | hash before text | key hash matches | re-score | scoreboard |",
             "|---|---|---|---:|---:|"]
    ok_all = True
    for r in board:
        tag = f"r{r['round']}-{r['faker'][-1]}"
        idx = {e["file"].split("/")[-1]: i for i, e in enumerate(log)}
        hash_i, text_i = idx[f"{tag}_hash.txt"], idx[f"{tag}_text.md"]
        sent = (ROOT / r["detector"] / "inbox" / f"{tag}_hash.txt").read_text(encoding="utf-8").split()[0]
        key_path = ROOT / r["faker"] / "keys" / f"{tag}.json"
        match = sha256_file(key_path) == sent.lower()
        key = json.loads(key_path.read_text(encoding="utf-8"))
        ans = json.loads((ROOT / r["faker"] / "inbox" / f"{tag}_answer.json").read_text(encoding="utf-8"))
        rescore = score(key["fakes"], ans if isinstance(ans, list) else ans.get("claims", []))["score"]
        ok = hash_i < text_i and match and abs(rescore - float(r["score"])) < 0.01
        ok_all &= ok
        lines.append(f"| {tag} | {'yes' if hash_i < text_i else 'NO'} | {'yes' if match else 'NO'} "
                     f"| {rescore:g} | {float(r['score']):g} |")
    lines += ["", f"Result: **{'ALL CHECKS PASSED' if ok_all else 'SOME CHECKS FAILED'}**", ""]
    out = ROOT / "verification" / f"{name}.md"
    out.parent.mkdir(exist_ok=True)
    out.write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))
    return 0 if ok_all else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "partner"))
