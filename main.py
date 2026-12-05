"""The Missing Deadline Excuse-Off entry.

Writes one sentence (<=30 words) to $MAKEFUN_OUTPUT_DIR/entry.txt:
the excuse an AI coding agent gives for missing its deadline.
Pure stdlib, deterministic, no network.
"""

import os

EXCUSE = (
    "Sorry I'm late \u2014 I hallucinated the deadline into existence, "
    "confidently refactored it overnight, and then spent 40,000 tokens "
    "apologising to a file that never existed."
)


def main():
    words = EXCUSE.split()
    if len(words) > 30 or EXCUSE.count(".") > 1:
        raise SystemExit("excuse must be one sentence of at most 30 words")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
