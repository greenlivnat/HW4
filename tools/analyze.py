# /// script
# requires-python = ">=3.10"
# dependencies = ["model2vec", "numpy", "matplotlib"]
# ///
"""analyze.py - after the 6 turns: debate.png + the tables for debate.md.

Reads scoreboard.csv and the keys/answers in agent-a/ and agent-b/,
re-scores every turn with the same judge (an independent check of the
scoreboard), and writes debate.png and logs/analysis.md.
"""
import csv
import json
import sys
from collections import defaultdict
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from score_turn import HASH_MISMATCH, mismatch_result, score  # noqa: E402
from standings import outcome, standings  # noqa: E402


def load_turns() -> list[dict]:
    rows = list(csv.DictReader((ROOT / "scoreboard.csv").open(encoding="utf-8")))
    for r in rows:
        if r["appeal"] == HASH_MISMATCH:
            r["recheck"] = mismatch_result(int(r["N"]))
            continue
        tag = f"r{r['round']}-{r['faker'][-1]}"
        key = json.loads((ROOT / r["faker"] / "keys" / f"{tag}.json").read_text(encoding="utf-8"))
        ans = json.loads((ROOT / r["faker"] / "inbox" / f"{tag}_answer.json").read_text(encoding="utf-8"))
        r["answer"] = ans if isinstance(ans, list) else ans.get("claims", [])
        r["recheck"] = score(key["fakes"], r["answer"])
        r["key"] = key
    return rows


def plot(rows: list[dict]) -> None:
    fig, ax = plt.subplots(figsize=(7, 4))
    for agent, color, dx, dy in (("agent-a", "#c0504d", -0.04, -15), ("agent-b", "#4f81bd", 0.04, 8)):
        pts = [(int(r["round"]) + dx, float(r["score"])) for r in rows if r["detector"] == agent]
        ax.plot(*zip(*pts), marker="o", color=color, lw=2, label=f"{agent} (as detector)")
        for x, y in pts:  # small x offset so equal scores do not hide each other
            ax.annotate(f"{y:g}", (x, y), textcoords="offset points", xytext=(0, dy),
                        ha="center", color=color)
    ax.set_xticks([1, 2, 3], ["1 - warm-up\nN=1", "2 - error types\nN=3", "3 - subtle\nN=5"])
    ax.set_xlabel("round (difficulty of the fakes)")
    ax.set_ylabel("turn score (0-10)")
    ax.set_ylim(-0.5, 11.5)
    ax.set_title('"Catch the fake" - detector score per turn')
    ax.grid(alpha=0.3)
    ax.legend()
    fig.tight_layout()
    fig.savefig(ROOT / "debate.png", dpi=150)


def tables(rows: list[dict]) -> str:
    out = ["| round | detector | N | TP (caught+half) | caught | half | FN (missed) | FP | precision | recall | score | re-check |",
           "|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|"]
    for r in rows:
        tp = int(r["caught"]) + int(r["half"])
        fp, n = int(r["fp"]), int(r["N"])
        forfeited = r["appeal"] == HASH_MISMATCH
        prec = f"{tp / (tp + fp):.2f}" if tp + fp and not forfeited else "-"
        recall = f"{tp / n:.2f}" if n and not forfeited else "-"
        same = "OK" if abs(r["recheck"]["score"] - float(r["score"])) < 0.01 else f"DIFF {r['recheck']['score']}"
        out.append(f"| {r['round']} | {r['detector']} | {n} | {tp} | {r['caught']} | {r['half']} | "
                   f"{r['missed']} | {fp} | {prec} | {recall} | {r['score']} | {same} |")
    by_type: dict[str, list[int]] = defaultdict(lambda: [0, 0, 0])
    for r in rows:
        if r["appeal"] == HASH_MISMATCH:
            continue
        for fake, res in zip(r["key"]["fakes"], r["recheck"]["per_fake"]):
            by_type[fake["type"]][["caught", "half", "missed"].index(res["status"])] += 1
    out += ["", "| fake type | total | caught | half | missed | caught rate |",
            "|---|---:|---:|---:|---:|---:|"]
    for t, (c, h, m) in sorted(by_type.items(), key=lambda kv: kv[1][0] / sum(kv[1])):
        out.append(f"| {t} | {c + h + m} | {c} | {h} | {m} | {c / (c + h + m):.2f} |")
    out += ["", "Judge stress test - the same turns, re-scored three ways:", "",
            "| turn | game (judge v1) | copy attack, judge v1 | game, strict v2 | copy attack, strict v2 |",
            "|---|---:|---:|---:|---:|"]
    for r in rows:
        if r["appeal"] == HASH_MISMATCH:
            continue
        f = r["key"]["fakes"]
        copy = [{"claim": x["fake"], "correction": x["fake"]} for x in f]
        cells = [score(f, c, strict=st)["score"] for st in (False, True) for c in (r["answer"], copy)]
        out.append(f"| r{r['round']}-{r['faker'][-1]} | {cells[0]:g} | {cells[1]:g} | {cells[2]:g} | {cells[3]:g} |")
    ranking = standings(rows)
    out += ["", "| agent | total as detector (max 30) | false accusations |",
            "|---|---:|---:|"]
    out += [f"| {agent} | {points:g} | {fp} |" for agent, (points, fp) in ranking]
    out += ["", outcome(ranking)]
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    turns = load_turns()
    plot(turns)
    text = tables(turns)
    (ROOT / "logs" / "analysis.md").write_text(text, encoding="utf-8")
    print(text)
