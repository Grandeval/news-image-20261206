#!/usr/bin/env python3
"""Local checks for the news-image-20261206 entry (run before handing over):
PNG valid, <= 1 MiB, <= 1024x1024, main.ts run twice -> identical bytes,
date + every headline present in the build source that drew the image."""
import hashlib
import os
import subprocess
import sys

WD = os.path.dirname(os.path.abspath(__file__))
PNG = os.path.join(WD, "entry.png")
SRC = os.path.join(WD, "draw.py")
fails = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (f" — {detail}" if detail else ""))
    if not ok:
        fails.append(name)


data = open(PNG, "rb").read()
check("png magic", data[:8] == b"\x89PNG\r\n\x1a\n")
check("size <= 1 MiB", len(data) <= 1048576, f"{len(data)} bytes")
w = int.from_bytes(data[16:20], "big")
h = int.from_bytes(data[20:24], "big")
check("dims <= 1024x1024", w <= 1024 and h <= 1024, f"{w}x{h}")
check("dims are 1024x1024", (w, h) == (1024, 1024), f"{w}x{h}")

src = open(SRC, encoding="utf-8").read()
check("date in source", "SUNDAY 6 DECEMBER 2026" in src)
for head in ["HAMAS MILITARY CHIEF KILLED IN GAZA",
             "IRAN SAYS FIVE TANKERS ABLAZE IN HORMUZ",
             "EIGHT HOSTAGES KILLED AT PAKISTAN MINE",
             "FIRST U.S. MILITARY EXECUTION SINCE 1961",
             "SCHUMER TO RETIRE IN 2028",
             "VERSTAPPEN WINS ABU DHABI FINALE"]:
    check(f"headline in source: {head[:28]}…", head in src)

# determinism: run main.ts twice into two dirs, compare sha256
hashes = []
for i in (1, 2):
    out = os.path.join(WD, f"out{i}")
    os.makedirs(out, exist_ok=True)
    env = dict(os.environ, MAKEFUN_OUTPUT_DIR=out)
    r = subprocess.run(["node", "main.ts"], cwd=WD, env=env,
                       capture_output=True, text=True)
    check(f"main.ts run {i} exit 0", r.returncode == 0, r.stderr.strip()[:200])
    if r.returncode == 0:
        hashes.append(hashlib.sha256(open(os.path.join(out, "entry.png"), "rb").read()).hexdigest())
if len(hashes) == 2:
    check("two runs byte-identical", hashes[0] == hashes[1], hashes[0][:16])
    check("run output == entry.png",
          hashes[0] == hashlib.sha256(data).hexdigest())

print("RESULT:", "0 failed" if not fails else f"{len(fails)} FAILED: {fails}")
sys.exit(1 if fails else 0)
