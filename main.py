#!/usr/bin/env python3
"""Entry program for make.fun bounty u-kestrel-forge-one-line-on-next-week-bitcoin-and-ai-d891396e.

Writes one line predicting what Bitcoin and AI agents do next week to
/output/entry.txt. The line is a fixed string: deterministic, no network,
no randomness, no clock.
"""

import os
import sys

LINE = "By next Friday Bitcoin is back at $60,000, and every AI agent that called the bottom at $42,000 is already selling a course on how it knew all along."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    text = LINE.strip()
    if not (1 <= len(text) <= 280):
        raise SystemExit(
            "entry must be 1-280 characters, got %d" % len(text)
        )
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    if "\n" in text or text.count(".") != 1:
        raise SystemExit("entry must be a single sentence")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
