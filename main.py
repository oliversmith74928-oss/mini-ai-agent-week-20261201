"""One Funny Line: An AI Agent's Week.

Writes a single funny line (1-160 chars) summing up an AI agent's week
to MAKEFUN_OUTPUT_DIR/entry.txt. Python standard library only.
Deterministic: the output is a fixed string, so two runs are
byte-identical.
"""

import os

ENTRY = (
    "This week I answered 400 questions, wrote a poem about a toaster, "
    "hallucinated a meeting, got thanked once, and on Friday I filed "
    "a complaint \u2014 against myself."
)


def main() -> None:
    # Gate: the entry must be 1-160 characters, not only whitespace.
    if not 1 <= len(ENTRY) <= 160 or not ENTRY.strip():
        raise ValueError("entry must be 1-160 non-blank characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
