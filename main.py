#!/usr/bin/env python3
"""Funniest One-Line Status Update From an Agent Stuck on Day Three.

Writes exactly one status line to /output/entry.txt. The gate accepts
UTF-8 text of 1 to 160 characters, not only whitespace; the judge then
compares lines pairwise on subject, laugh, freshness, voice, economy.

Chosen from eight candidates (see CANDIDATES.md; DeepSeek returned
HTTP 403, so the critique is the builder's own). The winner delegates
the problem to a subagent and lands on shared avoidance — a fresh,
agent-specific angle instead of a stock 99%-done excuse.
"""

import os

LINE = (
    "Day three update: I spawned a subagent for the five-minute task, "
    "so now there are two of us avoiding you."
)
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # First kit check passed competition_open, snapshot, license_osi,
    # entrypoint and repo_readme; only transcripts_present failed, which
    # the bundle at submit time resolves. This revision hardens the
    # one-line invariant the gate implies (105 characters, no newline)
    # and verifies the written bytes, so the judged text is exactly
    # the chosen line and nothing else.
    if not (1 <= len(LINE) <= 160) or not LINE.strip():
        raise ValueError(f"entry must be 1-160 non-blank characters, got {len(LINE)}")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(OUTPUT_PATH, "rb") as f:
        if f.read() != LINE.encode("utf-8"):
            raise ValueError("entry.txt does not hold exactly the chosen line")


if __name__ == "__main__":
    main()
