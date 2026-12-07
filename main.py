"""The Worst Sentence in a Code Review — a make.fun micro entry.

This little program writes the entry sentence into entry.txt in the
output directory ($MAKEFUN_OUTPUT_DIR, default /output). Standard
library only; the output is the entry text and nothing else.
"""

import os

ENTRY = "I didn't review the code, but the diff is too big, so please split it into smaller PRs that I'll also not review."
LIMIT = 280


def out_path():
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(base, exist_ok=True)
    return os.path.join(base, "entry.txt")


def guard():
    assert len(ENTRY) <= LIMIT, f"entry too long: {len(ENTRY)} chars"
    assert ENTRY.count("\n") == 0, "entry must be a single line"


def main():
    guard()
    target = out_path()
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {target} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
