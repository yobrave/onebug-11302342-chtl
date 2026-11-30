import json
import os
import shutil

THRESHOLD = 159


def run():
    location = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    handle = open(location, "r", encoding="utf-8")
    try:
        payload = handle.read().strip()
    finally:
        handle.close()

    if not payload:
        return {"pass": False, "reason": "nothing written"}

    if len(payload) > THRESHOLD:
        return {"pass": False, "reason": "too many characters"}

    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    if not os.path.isdir(folder):
        os.makedirs(folder)
    stamped = os.path.join(folder, "entry.txt")
    shutil.copyfile(location, stamped)
    return {"pass": True, "characters": len(payload), "folder": folder}


verdict = run()
print(json.dumps(verdict))
if not verdict["pass"]:
    raise SystemExit(3)
