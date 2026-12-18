#!/usr/bin/env python3
"""Cat's Out-of-Office (make.fun) — writes one funny out-of-office line.

The cat sets up the auto-reply while its owner is away on vacation.
Angle: the cat is on leave, but the "office" (the house) stays under its
supervision — it guards the place by sleeping on every surface, inbox
included, and handles urgent matters with total professionalism. The joke
lands on the last clause: the cat is present, on duty, and useless.
Standard library only; deterministic output.
"""

import os

LINE = (
    "Out of office: I'm on leave, but the house stays under my "
    "supervision. I'll sleep on every surface, including your inbox, "
    "and all urgent matters will be ignored professionally. — The Cat"
)


def main():
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"line is {len(text)} chars, gate needs 1-200"
    assert text.strip() == text and text, "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    print(f"Wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
