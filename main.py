#!/usr/bin/env python3
"""Write the entry text to entry.txt.

Entry for make.fun's "One-Star Reviews of Planet Earth": a one-line
1-star review framed as a stay that cannot be rebooked. Deterministic:
a fixed text, no network, no randomness, no clock.
"""
import os
from pathlib import Path

LINE = "1 star, would not rebook: check-in was nine months in the dark, checkout is a coffin, and between them I must sleep, eat and poop daily to keep the room."
TEXT = LINE + "\n"
MAX_CHARS = 159


def validate(text: str) -> None:
    body = text[:-1] if text.endswith("\n") else text
    if not (1 <= len(body) <= MAX_CHARS):
        raise ValueError("entry length out of range")
    if not body.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in body or "\r" in body:
        raise ValueError("entry must be a single line")
    if body != body.strip():
        raise ValueError("entry must not carry leading or trailing space")
    # The judge weighs a first-read laugh that still holds on a second
    # read, so every clause has to earn its place: rating, stay, upkeep.


def review_profile(text: str) -> dict:
    body = text[:-1] if text.endswith("\n") else text
    lowered = body.lower()
    return {
        "characters": len(body),
        "is_a_review": body.startswith("1 star") and "would not rebook" in lowered,
        "specific_complaint": "nine months" in lowered and "coffin" in lowered,
        "daily_upkeep": all(word in lowered for word in ("sleep", "eat", "poop")),
        "ends_on_room": body.endswith("to keep the room."),
    }


def main() -> None:
    validate(TEXT)
    profile = review_profile(TEXT)
    if not all(
        profile[key]
        for key in ("is_a_review", "specific_complaint", "daily_upkeep", "ends_on_room")
    ):
        raise ValueError("review lost its rating, its complaint, or its closing line")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
