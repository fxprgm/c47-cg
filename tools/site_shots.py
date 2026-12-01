#!/usr/bin/env python3
"""Make the website's screens: run each key script in site/shots/scripts on the PC build of the
add-in and save its screens as site/shots/png/NAME.png (396x224, what the CG50 shows).

    python3 tools/site_shots.py [SCRIPT_NAME...]     # all scripts, or only these (without .txt)

The scripts are those of the PC build (src/plat_host.c: key, wait, ...), with `shot NAME`
naming a screen. Every script starts from a fresh calculator (no saved state). Needs
build/c47cg_host_mini (tools/build_host.py --mini-gmp).
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.join(ROOT, "site", "shots", "scripts")
PNG = os.path.join(ROOT, "site", "shots", "png")
HOST = os.path.join(ROOT, "build", "c47cg_host_mini")


def main():
    if not os.path.isfile(HOST):
        sys.exit("no build/c47cg_host_mini: python3 tools/build_host.py --mini-gmp")
    names = sys.argv[1:] or sorted(f[:-4] for f in os.listdir(SCRIPTS) if f.endswith(".txt"))
    os.makedirs(PNG, exist_ok=True)
    made = 0
    for name in names:
        src = open(os.path.join(SCRIPTS, name + ".txt"), encoding="utf-8").read()
        tmp = tempfile.mkdtemp(prefix="c47shots-")
        try:
            shots = []

            def shot(m):
                shots.append(m.group(1))
                return f"shot {os.path.join(tmp, m.group(1))}.ppm"
            script = re.sub(r"^shot\s+([\w-]+)\s*$", shot, src, flags=re.M)
            path = os.path.join(tmp, "script.txt")
            open(path, "w", encoding="utf-8").write(script)
            r = subprocess.run([HOST, path, os.path.join(tmp, "files")], cwd=tmp,
                               capture_output=True, text=True)
            if r.returncode:
                sys.exit(f"{name}: the PC build stopped ({r.returncode}):\n{r.stderr[-2000:]}")
            for s in shots:
                Image.open(os.path.join(tmp, s + ".ppm")).save(os.path.join(PNG, s + ".png"))
                made += 1
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
    print(f"{made} screens from {len(names)} scripts in {PNG}")


if __name__ == "__main__":
    main()
