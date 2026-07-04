from __future__ import annotations

import csv
import hashlib
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "metadata" / "manifest.csv"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> None:
    errors = []
    with MANIFEST.open("r", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            path = ROOT / row["path"]
            if not path.exists():
                errors.append(f"missing: {row['path']}")
                continue
            size = str(path.stat().st_size)
            digest = sha256(path)
            if size != row["bytes"]:
                errors.append(f"size mismatch: {row['path']} expected {row['bytes']} got {size}")
            if digest != row["sha256"]:
                errors.append(f"sha256 mismatch: {row['path']}")
    if errors:
        raise SystemExit("\n".join(errors))
    print("Manifest validation passed.")


if __name__ == "__main__":
    main()
