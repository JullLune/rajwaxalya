"""Reassemble the published NECA Portable HTML from the exact release data."""
from pathlib import Path
from hashlib import sha256
import gzip
import json
import re

root = Path(__file__).resolve().parent
meta = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
pieces = []
for index, part in enumerate(meta["parts"]):
    expected = f"part-{index:02d}.bin"
    if part["file"] != expected or not re.fullmatch(r"part-\d{2}\.bin", expected):
        raise SystemExit("Unexpected release part.")
    data = (root / expected).read_bytes()
    if len(data) != part["size"]:
        raise SystemExit(f"Wrong size for {expected}.")
    pieces.append(data)
original = gzip.decompress(b"".join(pieces))
if len(original) != meta["original_bytes"] or sha256(original).hexdigest() != meta["sha256"]:
    raise SystemExit("NECA release integrity check failed.")
with Path("NECA_Portable.html").open("xb") as f:
    f.write(original)
print("Verified and created NECA_Portable.html")
