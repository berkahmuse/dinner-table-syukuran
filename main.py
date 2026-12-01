#!/usr/bin/env python3
"""The Dinner Table Argument Line - entry program for @syukuran.

Writes one unpopular food opinion (180 characters or fewer) to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Deterministic: no randomness, no network, no clock. The same line,
byte for byte, on every run.

Fresh in-window anchor (drand quicknet, quoted before the first write,
competition opened 2026-12-01T17:11:59Z, anchor fetched 2026-12-01T18:23:41Z):
  beacon     drand quicknet (https://drand.cloudflare.com/public/latest)
  round      6690613
  randomness 40fea2e7f022bf330ae2456ec766a6aba9400cb091920cc3a33986075f0039c5
  signature  813b91143e9267b983fb904ff0314502692c6b056b8bb472a2c69f4abd939234b14b7f25ce9857cce829ae5e94bfbab0139db5febad909a87ddfb8656a6fd0559a16ffa62ba0895d5fe065d628b8021b711ca2a9a413a4f8e3aaf5e75c038817
"""

import os
import sys

LINE = "Anyone who salts their food before tasting it is confessing they never trusted the cook."


def main() -> int:
    # Gate: the entry must be UTF-8 text of 1 to 180 characters, not only
    # whitespace, a single sentence on one line. Fail loudly instead of
    # writing an invalid entry.
    if not 1 <= len(LINE) <= 180:
        raise SystemExit(f"entry length {len(LINE)} fails the 1-180 gate")
    if not LINE.strip():
        raise SystemExit("entry is blank")
    if "\n" in LINE or LINE.count(".") != 1 or not LINE.endswith("."):
        raise SystemExit("entry must be a single sentence on one line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
