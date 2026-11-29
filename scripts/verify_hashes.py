"""Verify SHA-256 hashes of evidence files listed in SHA256SUMS.txt.
Usage (from repository root):  python scripts/verify_hashes.py
"""
import hashlib, sys, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
sums = root / "SHA256SUMS.txt"
ok = True
for line in sums.read_text().splitlines():
    if not line.strip() or line.startswith("#"):
        continue
    expected, name = line.split(maxsplit=1)
    name = name.strip().lstrip("*")
    actual = hashlib.sha256((root / name).read_bytes()).hexdigest()
    status = "OK      " if actual == expected else "MISMATCH"
    ok &= actual == expected
    print(f"{status} {name}")
sys.exit(0 if ok else 1)
