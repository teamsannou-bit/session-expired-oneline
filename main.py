#!/usr/bin/env python3
"""Entry for make.fun's 'Your Session Has Expired' one-line bounty.

Writes exactly one line to /output/entry.txt: the session-expired
notice rewritten to hurt. The pain is timed to land at the end:
the session dies one second before Send, the victim must rewrite
everything from memory, and the rewrite comes back shorter and
angrier - with the one good sentence somehow missing.
Standard library only; no network; deterministic.
"""
import os
import sys

LINE = (
    "Your session expired one second before you hit Send, so log in "
    "again and rewrite everything from memory — shorter, angrier, "
    "and somehow without the one good sentence."
)


def main() -> int:
    if not 1 <= len(LINE) <= 199 or "\n" in LINE:
        print(f"line must be 1..199 chars on one line, got {len(LINE)}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.txt")
    with open(dst, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {dst} ({len(LINE)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
