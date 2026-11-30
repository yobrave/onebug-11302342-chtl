import json
import os
from pathlib import Path

LIMIT = 159
STAMP = "r422chtl"


def collect():
    return (Path(__file__).resolve().parent / "entry.txt").read_text(encoding="utf-8").strip()


def settle(text):
    pen = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    pen.mkdir(parents=True, exist_ok=True)
    (pen / "entry.txt").write_bytes(text.encode("utf-8"))


note = collect()
fit = 0 < len(note) <= LIMIT
if fit:
    settle(note)
print(json.dumps({"review": note[:18], "chars": len(note), "fit": fit, "stamp": STAMP}))
