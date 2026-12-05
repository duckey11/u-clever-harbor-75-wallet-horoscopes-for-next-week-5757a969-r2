#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week — make.fun entry.

Writes one horoscope line to /output/entry.txt (or $OUTPUT_DIR/entry.txt).
Stdlib only, deterministic.
"""

import os
from pathlib import Path

ENTRY = "The stars say your wallet finally stops bleeding next week, healed at last, completely empty."


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"

    text = ENTRY
    assert 1 <= len(text) <= 140, f"entry must be 1-140 characters, got {len(text)}"
    words = text.split()
    assert 1 <= len(words) <= 20, f"entry must be at most 20 words, got {len(words)}"
    assert text.strip() == text, "entry must not have leading/trailing whitespace"
    assert "\n" not in text, "entry must be a single line"

    target.write_text(text, encoding="utf-8", newline="")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
