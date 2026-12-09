#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint entry.

Writes a single one-line joke about Wi-Fi passwords to /output/entry.txt.
Stdlib only, no network.
"""

import os

JOKE = (
    "I changed the Wi-Fi password to something unguessable. "
    "It worked \u2014 nobody in this house has had internet since Tuesday."
)


def main() -> None:
    text = JOKE.strip()
    assert 1 <= len(text) <= 140, f"joke is {len(text)} chars, must be 1-140"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
