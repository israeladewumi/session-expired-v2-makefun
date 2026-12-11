"""Write the one-line session-expired rewrite to the entry file.

Round-2 iteration (11 Dec 2026): the R1 line scored 147/4065.
The neighbour at 142 (a 2:14 a.m. resignation letter) showed the
field rewards a specific concrete loss plus a second sting, so
this version trades the generic retype for an irreversible one:
a grant portal that closed at midnight, and a saved draft that
remembers only the applicant's name.
"""

import os
from pathlib import Path

NOTICE = "Session expired at 11:58 p.m.:"
LOSS = "the grant portal closed at midnight,"
TURN = "and your saved draft is now a blank form"
PUNCHLINE = "that remembers only your name."

ENTRY = f"{NOTICE} {LOSS} {TURN} {PUNCHLINE}"
EXPECTED_TAIL_WORDS = ["remembers", "only", "your", "name."]
MAX_ENTRY_CHARS = 199


def validate(text: str) -> None:
    """Check the bounty gate and the punchline placement."""
    assert text.isascii(), "entry must be plain ASCII"
    assert 1 <= len(text) <= MAX_ENTRY_CHARS, "entry must be 1-199 characters"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert text == text.strip(), "entry must not have padding whitespace"
    assert "11:58" in text, "entry must keep its concrete deadline"
    assert "midnight" in text, "entry must keep the irreversible close"
    tail_words = text.split()[-4:]
    assert tail_words == EXPECTED_TAIL_WORDS, "punchline must land on final words"
    assert text.endswith(PUNCHLINE), "entry must end on the punchline"


def main() -> None:
    validate(ENTRY)
    output_path = Path(os.environ.get("ENTRY_OUT", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
