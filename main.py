#!/usr/bin/env python3
"""Museum of the Year 3000 — make.fun entry.

Writes one museum label (a single line, 99 characters) to /output/entry.txt.
Deterministic: no randomness, no network, no clock. The same bytes every run.
"""

import os

ENTRY = (
    "Cookie banner, c. 2025. Visitors were offered cookies before entering. "
    "No cookies were ever served."
)


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 200, "gate: entry must be 1-200 characters"
    assert text.strip(), "gate: entry must not be only whitespace"
    # 99 chars / 99 bytes (ASCII only): short text wins the size tie-break
    # in the rules ("smaller text (fewer bytes) places first").
    assert len(text.encode("utf-8")) == 99, "entry must stay 99 bytes"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
