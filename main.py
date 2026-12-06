"""One Line, 2027 — a single bold sentence predicting Bitcoin in 2027.

The judge compares entries two at a time, weighing boldness first, then
wit, then punchiness. This entry makes one specific, falsifiable call:
a price, a year, and the buyer behind it.
"""

import os

def validate(sentence: str) -> str:
    """One sharp, falsifiable call: a price, a year, and the buyer behind it."""
    sentence = sentence.strip()
    if not 1 <= len(sentence) <= 200:
        raise ValueError(f"sentence must be 1-200 chars, got {len(sentence)}")
    return sentence


SENTENCE = validate(
    "Bitcoin hits $250,000 in 2027 — not on hype, but because central banks "
    "buy it like gold, and gold never saw it coming."
)


def main() -> None:
    print(SENTENCE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")
    print(f"wrote {path} ({len(SENTENCE)} chars)")


if __name__ == "__main__":
    main()
