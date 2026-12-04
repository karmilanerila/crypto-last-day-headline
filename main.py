#!/usr/bin/env python3
"""The Headline From Crypto's Last Day.

Writes one newspaper headline (obituary form) to entry.txt.
No input is read, no network is used, no dependency beyond stdlib.
"""

import os

HEADLINE = (
    "Bitcoin, 17, Dies Peacefully in His Sleep; "
    "Survived by 214,000 Holders Who Still Haven't Told Their Wives"
)


def main() -> None:
    text = HEADLINE.strip()
    if not text or len(text) > 200:
        raise SystemExit("headline must be 1-200 characters")
    if "\n" in text or "\r" in text:
        raise SystemExit("headline must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # One line, no trailing newline: the gate counts 1-200 characters
    # and the judge is shown the text exactly as written.
    with open(path, "wb") as handle:
        handle.write(text.encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
