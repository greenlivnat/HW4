# /// script
# requires-python = ">=3.10"
# ///
"""keyhash.py FILE [EXPECTED] -> prints the SHA-256 fingerprint of FILE.

With EXPECTED it also checks the fingerprint and exits 1 on a mismatch,
so the detector can verify that the faker did not change the key.
"""
import hashlib
import sys
from pathlib import Path


def sha256_file(path: str | Path) -> str:
    """Return the hex SHA-256 of the exact bytes of a file."""
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main(argv: list[str]) -> int:
    if len(argv) not in (2, 3):
        print(__doc__.strip())
        return 2
    digest = sha256_file(argv[1])
    print(digest)
    if len(argv) == 3:
        ok = digest == argv[2].strip().lower()
        print("MATCH" if ok else "MISMATCH")
        return 0 if ok else 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
