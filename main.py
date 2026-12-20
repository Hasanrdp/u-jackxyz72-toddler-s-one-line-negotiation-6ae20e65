#!/usr/bin/env python3
"""Toddler's One-Line Negotiation entry.

Writes one toddler negotiation line to /output/entry.txt.
Standard library only, deterministic, no network.
"""

import hashlib
import os

LINE = (
    "Mama, broccoli makes me strong, right? "
    "Feel my arm, I'm strong enough to say no already!"
)


EXPECTED_BYTES = 88
EXPECTED_SHA256 = "0dc16da32cefc1d30c8b03568e6b524c1f8a4447b59fd3168ab3e0a1d48e9c0c"


def main():
    data = LINE.encode("utf-8")
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert "\n" not in LINE
    assert len(data) == EXPECTED_BYTES, len(data)
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
