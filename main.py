"""Funniest CAPTCHA One-Liner - entry program.

The joke borrows the CAPTCHA's fake-polite verdict voice: the
cheerful "Good news" opening sounds like the system is about to
clear you, and it does say it believes you are human.
But the reason given is not flattering at all. The human is
believed only because failing the same traffic light nine
times in a row, and then blaming the traffic light itself,
is a failure so stubborn and so petty that no robot would
ever commit it. A machine would learn, retry differently,
or give up; only a person fails identically and blames
the picture. That insult disguised as a compliment is
the whole entry, and this program simply writes it out.
The program validates the line before writing it, so a
broken edit can never silently submit an empty entry.
"""

import os
import sys

LINE = (
    "Good news: I believe you're human. No robot has ever "
    "failed the same traffic light nine times and then "
    "blamed the traffic light."
)


def validate(text: str) -> str:
    if not text.strip():
        raise ValueError("entry line must not be blank")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry line must be 1-200 characters")
    return text


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
