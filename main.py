"""Write the one-line session-expired rewrite to the entry file.

Comic mechanism (round-2 iteration): the 11:58 p.m. timestamp makes
the loss concrete and irreversible, the midnight portal close removes
any chance to retype, and the blank-form punchline lands last because
the form kept only the one thing that was never at risk: your name.
"""

import os
from pathlib import Path

TIMESTAMP_HOOK = "Session expired at 11:58 p.m.:"
PORTAL_CLOSE_TURN = "the grant portal closed at midnight,"
BLANK_FORM_PUNCHLINE = "and your saved draft is now a blank form that remembers only your name."

ENTRY = " ".join([TIMESTAMP_HOOK, PORTAL_CLOSE_TURN, BLANK_FORM_PUNCHLINE])
MAX_ENTRY_CHARS = 199
PUNCHLINE_TAIL = "only your name."
EXPECTED_TAIL_WORDS = ["remembers", "only", "your", "name."]
REQUIRED_MECHANISM_PHRASES = ("11:58 p.m.", "midnight", "blank form")


def validate(text: str) -> None:
    """Check the bounty gate and that the comic mechanism survives intact."""
    assert text.isascii(), "entry must be plain ASCII"
    assert 1 <= len(text) <= MAX_ENTRY_CHARS, "entry must be 1-199 characters"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert text == text.strip(), "entry must not have padding whitespace"
    assert "  " not in text, "entry must not contain double spaces"
    for phrase in REQUIRED_MECHANISM_PHRASES:
        assert phrase in text, f"entry must keep mechanism phrase: {phrase}"
    assert text.split()[-4:] == EXPECTED_TAIL_WORDS, "punchline must land on final words"
    assert text.endswith(PUNCHLINE_TAIL), "entry must end on the punchline tail"


def main() -> None:
    validate(ENTRY)
    output_path = Path(os.environ.get("ENTRY_OUT", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
