"""The painfully honest out of office.

Entry for the make.fun bounty
u-po-pu-the-painfully-honest-out-of-office-63e7ca0b.

The reply: an out-of-office auto-reply that is painfully
honest and still polite. It admits the private truth — that
answering emails exactly like this one is what drained the
sender's batteries — while staying warm and professional:
recharging, returning Monday, rested. The turn of phrase
a reader would quote is the closing: "rested and barely
caught up". One sentence, well under 200 characters.

The program writes the single auto-reply to /output/entry.txt.
"""

import os

ENTRY = (
    "I'm away this week, recharging the batteries I drained "
    "answering emails exactly like yours; I return Monday, "
    "rested and barely caught up."
)


def main() -> None:
    line = ENTRY.strip()
    if not line:
        raise ValueError("entry must not be empty or whitespace only")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(line)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()

