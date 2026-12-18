"""Read-only audit of the recorded game using the cached production embeddings."""

import csv
import hashlib
import json
from collections import Counter, defaultdict
from datetime import datetime
from math import comb
from pathlib import Path

import numpy as np
from model2vec import StaticModel

ROOT = Path(__file__).resolve().parents[1]


def read_json(path):
    return json.loads(path.read_bytes())


def digest(data):
    return hashlib.sha256(data).hexdigest()


def grade(fakes, claims, similarity, strict=False):
    candidates = sorted(
        ((similarity(claim["claim"], fake["fake"]), ci, fi)
         for ci, claim in enumerate(claims) for fi, fake in enumerate(fakes)),
        reverse=True,
    )
    grades = {}
    assigned = set()
    for strength, ci, fi in candidates:
        if strength < 0.75:
            break
        if ci in assigned or fi in grades:
            continue
        fix = claims[ci]["correction"]
        truth_similarity = similarity(fix, fakes[fi]["truth"])
        full = truth_similarity >= 0.80 and (
            not strict or truth_similarity > similarity(fix, fakes[fi]["fake"])
        )
        grades[fi] = ("caught" if full else "half", strength, truth_similarity)
        assigned.add(ci)
    counts = Counter(grade[0] for grade in grades.values())
    n = len(fakes)
    caught, half = counts["caught"], counts["half"]
    fp = len(claims) - len(assigned)
    points = round(max(0, 10 * (caught + half / 2) / n - fp), 2)
    return (n, caught, half, n - len(grades), fp, points), grades


def main():
    events = [json.loads(line) for line in (ROOT / "logs/messages.jsonl").read_bytes().splitlines()]
    with (ROOT / "scoreboard.csv").open(encoding="utf-8", newline="") as stream:
        board = list(csv.DictReader(stream))
    rounds = [(rnd, faker, detector) for rnd in (1, 2, 3)
              for faker, detector in (("agent-a", "agent-b"), ("agent-b", "agent-a"))]
    assert [(int(row["round"]), row["faker"], row["detector"]) for row in board] == rounds
    assert len(events) == 36
    times = [datetime.fromisoformat(event["ts"]) for event in events]
    assert times == sorted(times)
    model = StaticModel.from_pretrained("minishlab/potion-base-8M")

    def similarity(a, b):
        if not a.strip() or not b.strip():
            return 0.0
        first, second = model.encode([a, b])
        denominator = float(np.linalg.norm(first) * np.linalg.norm(second))
        return float(np.dot(first, second) / denominator) if denominator else 0.0

    fields = ("N", "caught", "half", "missed", "fp", "score")
    totals = defaultdict(Counter)
    experiment = [0, 0, 0, 0]
    types = defaultdict(Counter)
    topics = defaultdict(set)
    copied_above_threshold = 0
    for index, ((rnd, faker, detector), row) in enumerate(zip(rounds, board)):
        tag = f"r{rnd}-{faker[-1]}"
        steps = ("hash.txt", "text.md", "answer.json", "score.json", "key.json", "verify.json")
        delivered = {}
        offset = index * len(steps)
        for step, event in zip(steps, events[offset:offset + len(steps)]):
            sender, receiver = (detector, faker) if step in ("answer.json", "verify.json") else (faker, detector)
            relative = f"inbox/{tag}_{step}"
            assert (event["round"], event["from"], event["to"], event["file"]) == (rnd, sender, receiver, relative)
            payload = (ROOT / receiver / relative).read_bytes()
            assert digest(payload) == event["sha256"], relative
            assert payload.decode("utf-8")[:160] == event["preview"], relative
            delivered[step] = payload
        fingerprint = delivered["hash.txt"].decode().strip()
        key_path = ROOT / faker / "keys" / f"{tag}.json"
        assert digest(delivered["key.json"]) == fingerprint == digest(key_path.read_bytes())
        text = delivered["text.md"]
        assert text == (ROOT / faker / "turns" / f"{tag}.md").read_bytes()
        key = read_json(key_path)
        fakes = key["fakes"]
        assert (key["round"], key["faker"], len(fakes)) == (rnd, faker, 2 * rnd - 1)
        topics[rnd].add(key["topic"])
        assert len({fake["id"] for fake in fakes}) == len(fakes)
        for fake in fakes:
            assert text.decode().count(fake["fake"]) == 1, (tag, fake["id"])
        claims = json.loads(delivered["answer.json"])
        assert isinstance(claims, list) and all(set(claim) == {"claim", "correction"} for claim in claims)
        verdict = json.loads(delivered["verify.json"])
        assert verdict["hash"] == "MATCH" and verdict["appeal"] == row["appeal"] == "none"
        baseline, grades = grade(fakes, claims, similarity)
        sent_score = json.loads(delivered["score.json"])
        assert baseline == tuple(float(row[field]) for field in fields)
        assert baseline == tuple(sent_score[field] for field in fields)
        for fi, (status, match, fix) in grades.items():
            entry = sent_score["per_fake"][fi]
            assert (entry["id"], entry["type"], entry["status"], entry["cos_claim_fake"], entry["cos_fix_truth"]) == (
                fakes[fi]["id"], fakes[fi]["type"], status, round(match, 3), round(fix, 3)
            )
            types[fakes[fi]["type"]][status] += 1
            if status == "half":
                print(f"{tag} fake {entry['id']} half: claim={match:.6f}, fix={fix:.6f}")
        totals[detector].update(dict(zip(fields, baseline)))
        copies = [{"claim": fake["fake"], "correction": fake["fake"]} for fake in fakes]
        copied_above_threshold += sum(similarity(fake["fake"], fake["truth"]) >= 0.80 for fake in fakes)
        variants = [grade(fakes, answer, similarity, strict)[0][-1]
                    for strict in (False, True) for answer in (claims, copies)]
        experiment = [total + value for total, value in zip(experiment, variants)]
        print(f"{tag} log {offset + 1}-{offset + 6} key {fingerprint} "
              f"hash/text {events[offset]['ts'][11:]}/{events[offset + 1]['ts'][11:]} "
              f"N/caught/half/missed/FP/score {baseline} experiments {variants}")
    assert all(len(values) == 1 for values in topics.values())
    assert len(set.union(*topics.values())) == 3
    for detector, counts in sorted(totals.items()):
        tp = counts["caught"] + counts["half"]
        print(f"{detector}: {counts['score']:g} points, precision {tp}/{tp + counts['fp']}, "
              f"recall {tp}/{tp + counts['missed']}, full corrections {counts['caught']}/{counts['N']}")
    print("Type counts:", dict(types))
    print("Experiment totals:", experiment, "copy cosine >= 0.80:", copied_above_threshold)
    a, b = totals["agent-a"], totals["agent-b"]
    successes = a["caught"] + b["caught"]
    probabilities = {x: comb(a["N"], x) * comb(b["N"], successes - x) / comb(a["N"] + b["N"], successes)
                     for x in range(max(0, successes - b["N"]), min(a["N"], successes) + 1)}
    print("Fisher two-sided p:", sum(p for p in probabilities.values() if p <= probabilities[a["caught"]]))
    print("Checked all 36 deliveries and all six turns.")


if __name__ == "__main__":
    main()
