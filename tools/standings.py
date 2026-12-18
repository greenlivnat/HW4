"""Report official standings from an existing scoreboard without writing files."""

import argparse
import csv
from decimal import Decimal
from pathlib import Path


def standings(rows):
    totals = {}
    for row in rows:
        detector = row["detector"]
        score, fp = totals.get(detector, (Decimal(0), 0))
        totals[detector] = score + Decimal(str(row["score"])), fp + int(row["fp"])
    return sorted(totals.items(), key=lambda entry: (-entry[1][0], entry[1][1]))


def outcome(ranking):
    if len(ranking) < 2:
        return "Winner unavailable: fewer than two detectors."
    if ranking[0][1] == ranking[1][1]:
        return "Tie: total scores and false accusations are equal."
    winner, (score, fp) = ranking[0]
    return f"Winner: {winner} ({score:g} points, {fp} false accusations)."


def game_result(path):
    with path.open(encoding="utf-8", newline="") as stream:
        return outcome(standings(csv.DictReader(stream)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scoreboard", nargs="?", type=Path, default=Path(__file__).resolve().parents[1] / "scoreboard.csv")
    print(game_result(parser.parse_args().scoreboard))
