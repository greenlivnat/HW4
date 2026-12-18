# /// script
# requires-python = ">=3.10"
# dependencies = ["model2vec", "numpy"]
# ///
"""judge_tools.py - the judge from the class exercise (Levenshtein + cosine).

  uv run tools/judge_tools.py "text one" "text two"

cosine() uses the static embedding model minishlab/potion-base-8M (model2vec).
The model is downloaded once and cached. If it cannot be loaded, the judge
stops with an error: it never falls back to a weaker metric silently.
"""
import os
import sys
from functools import lru_cache

import numpy as np

MODEL_NAME = "minishlab/potion-base-8M"


@lru_cache(maxsize=2)
def _model(revision: str | None = None):
    from model2vec import StaticModel

    revision = revision or os.environ.get("HW4_MODEL_REVISION")
    if not revision:
        return StaticModel.from_pretrained(MODEL_NAME)

    from huggingface_hub import snapshot_download

    snapshot = snapshot_download(MODEL_NAME, revision=revision,
                                 allow_patterns=["config.json", "model.safetensors", "tokenizer.json", "README.md"])
    return StaticModel.from_pretrained(snapshot)


def cosine(a: str, b: str, *, revision: str | None = None) -> float:
    """Cosine similarity of the two sentence embeddings, in [-1, 1]."""
    if not a.strip() or not b.strip():
        return 0.0
    va, vb = _model(revision).encode([a, b])
    den = float(np.linalg.norm(va) * np.linalg.norm(vb))
    return float(np.dot(va, vb) / den) if den else 0.0


def levenshtein_ratio(a: str, b: str) -> float:
    """1 - edit_distance / max_len, in [0, 1] (character level)."""
    if a == b:
        return 1.0
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return 1.0 - prev[-1] / max(len(a), len(b))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print(__doc__.strip())
        sys.exit(2)
    x, y = sys.argv[1], sys.argv[2]
    print(f"levenshtein {levenshtein_ratio(x, y):.2f}  cosine {cosine(x, y):.2f}")
