#!/usr/bin/env python3
"""AgentQuest v2 — one sentence to grow AgentQuest.

Entry (D1, Swiss PROXY winner 2.30/3.0, beat v1 0.75-0.25 both orders):
    Pin one fresh verified free mint to the check-in screen every day, so the
    daily tap hands holders a new mint to claim before that day's offer expires.

Writes entry.txt with exactly that sentence (150 bytes, no trailing newline)
into MAKEFUN_OUTPUT_DIR (or ./output when unset). Self-validates before
writing: 1-240 characters, a single line, exactly one sentence. Round-trip
verifies after writing: reads entry.txt back and fails loudly if the bytes
on disk differ from the sentence.
"""

import os
import sys

# sys.path bootstrap: make the script's own directory importable even when
# run with `python3 -P -s` (grader flags) from any working directory.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

SENTENCE = (
    "Pin one fresh verified free mint to the check-in screen every day, "
    "so the daily tap hands holders a new mint to claim before that day's "
    "offer expires."
)


def validate(sentence):
    """Gate: 1-240 chars, a single line, exactly one sentence."""
    if not (1 <= len(sentence) <= 240):
        raise ValueError(f"entry length {len(sentence)} outside 1-240")
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("entry must be a single line")
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return True


def main():
    validate(SENTENCE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)
    # Round-trip verify: what landed on disk must be the sentence, exactly.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != SENTENCE:
        raise RuntimeError("round-trip verify failed: entry.txt != SENTENCE")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
