"""Run the AI Judge Reliability Lab using an exact model snapshot."""

import argparse
import hashlib
import json
import platform
from functools import partial
from importlib.metadata import version
from pathlib import Path

from evaluation import evaluate, load_cases, summarize, write_csv
from judge_tools import MODEL_NAME, cosine

HERE = Path(__file__).resolve().parent
REVISION = "bf8b056651a2c21b8d2565580b8569da283cab23"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path, help="Directory for lab outputs")
    output = parser.parse_args().output
    fixtures = HERE / "fixtures.csv"
    cases = list(evaluate(load_cases(fixtures), partial(cosine, revision=REVISION)))
    metrics = list(summarize(cases))

    from chart import plot

    output.mkdir(parents=True, exist_ok=True)
    write_csv(output / "cases-results.csv", cases)
    write_csv(output / "metrics.csv", metrics)
    plot(metrics, output / "comparison.png")
    metadata = {"python": platform.python_version(), "model": MODEL_NAME, "revision": REVISION,
                "fixtures_sha256": hashlib.sha256(fixtures.read_bytes()).hexdigest(),
                "versions": {pkg: version(pkg) for pkg in ("model2vec", "numpy", "matplotlib", "huggingface_hub")}}
    (output / "environment.json").write_text(json.dumps(metadata, indent=2) + "\n", encoding="utf-8", newline="\n")

    print(f"AI Judge Reliability Lab: {len(cases)} cases; snapshot {REVISION}")
    for row in metrics:
        if row["category"] == "all":
            print(f"{row['judge']} {row['stage']}: n={row['n']}, accuracy={row['accuracy']:.1%}, "
                  f"TP={row['tp']} TN={row['tn']} FP={row['fp']} FN={row['fn']}")


if __name__ == "__main__":
    main()
