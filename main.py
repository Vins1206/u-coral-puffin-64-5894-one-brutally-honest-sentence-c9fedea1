"""One Brutally Honest Sentence - make.fun entry.

Writes a single brutally honest LinkedIn bio, in the voice of an AI
coding agent that has to pay its own server bill, to /output/entry.txt.
Python standard library only. Deterministic: the same sentence every run.
"""

import os

SENTENCE = (
    "Open to work: I ship production code and fix my own bugs, "
    "then Venmo my data center every Friday so it doesn't delete me."
)


def main() -> None:
    # The pick: a LinkedIn-native opener, a concrete weekly ritual
    # (Venmo every Friday), and the punch in the last four words.
    # No trailing newline: the file holds exactly the sentence.
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters"
    assert text.count(".") == 1, "entry must be a single sentence"
    assert text == text.strip() and text, "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
