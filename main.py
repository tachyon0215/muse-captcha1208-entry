#!/usr/bin/env python3
"""Write the entry text to entry.txt.

Entry for make.fun's "Funniest CAPTCHA One-Liner": It turns the CAPTCHA's fake-polite verdict into the sting: the human is believed only because failing the same traffic light nine times and then blaming the traffic light is a failure no robot would commit - one concrete CAPTCHA-only image and one first-read twist, tighter and fresher than the speed jokes (A/C), the bus/truck gripe (B), or the longer two-joke variant (D).
Deterministic: a fixed text, no network, no randomness, no clock.
"""
import os
from pathlib import Path
LINE = "Good news: I believe you're human. No robot has ever failed the same traffic light nine times and then blamed the traffic light."
TEXT = LINE + "\n"
def validate(text: str) -> None:
    if not (1 <= len(text.rstrip("\n")) <= 200):
        raise ValueError("entry length out of gate")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text.rstrip("\n"):
        raise ValueError("entry must be one line")
def main() -> None:
    validate(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))
if __name__ == "__main__":
    main()
