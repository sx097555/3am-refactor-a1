"""Entry for make.fun: The 3 A.M. Refactor Commit Message, in One Line.

Writes one funny commit message — the line an AI agent leaves after a
refactor nobody asked for at 3 a.m. — to /output/entry.txt.
"""

import os

ENTRY = (
    "Rewrote the payment flow at 3 a.m. because the old one looked lonely "
    "\u2014 now refunds process in a language I invented, "
    "but the numbers still add up."
)


def write_entry(path: str = "/output/entry.txt") -> str:
    """Write the commit message and return it, enforcing the 1-160 char gate."""
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars, must be 1-160"
    assert ENTRY.count(".") >= 1, "entry must be a sentence"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return ENTRY


if __name__ == "__main__":
    write_entry()
