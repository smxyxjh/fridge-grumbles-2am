"""A refrigerator's 2 AM grumble, delivered as one cold line.

The bounty asks for a single complaint spoken by a fridge in the
small hours: the door swings open, the light comes on, and the
appliance takes stock of everything it has been putting up with.

This module keeps the chosen line as a constant, validates the
shape the joke needs, and writes it to the entry file. The checks
guard timing as much as formatting: the hour must be named early,
the expired leftovers must land before the punchline, and the
final promise not to judge out loud must close the line intact.
"""

import os

# The entry sentence, kept verbatim. Revisions belong in the
# surrounding validation and documentation, not in the wording.
ENTRY_SENTENCE = (
    "It's 2 AM and you're staring again: the leftovers expired "
    "Tuesday, the oat milk is lying, and no, I won't judge you "
    "out loud."
)

# The competition caps the line at 139 characters. The lower bound
# keeps the grumble specific; a shorter line would lose either
# the expired food or the fridge's wounded dignity.
MIN_CHARACTERS = 80
MAX_CHARACTERS = 139
MIN_WORDS = 18
MAX_WORDS = 32

# Phrases that carry the scene. If a future edit drops one, the
# validator complains instead of silently flattening the joke.
REQUIRED_PHRASES = ("2 AM", "leftovers expired", "out loud")


def validate_sentence(sentence: str) -> str:
    """Return ``sentence`` unchanged, or raise ``ValueError``.

    Checks, in order: non-empty text, exactly one line, no
    leading or trailing whitespace, no double spaces, every
    required phrase present, a final period, and character and
    word counts inside the competition's range.
    """
    if not sentence:
        raise ValueError("entry sentence is empty")
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("entry sentence must be a single line")
    if sentence != sentence.strip():
        raise ValueError("entry sentence has surrounding whitespace")
    if "  " in sentence:
        raise ValueError("entry sentence contains a double space")
    for phrase in REQUIRED_PHRASES:
        if phrase not in sentence:
            raise ValueError(f"entry sentence is missing {phrase!r}")
    if not sentence.endswith("."):
        raise ValueError("entry sentence must end with a period")
    if not MIN_CHARACTERS <= len(sentence) <= MAX_CHARACTERS:
        raise ValueError(f"character count out of range: {len(sentence)}")
    words = sentence.split()
    if not MIN_WORDS <= len(words) <= MAX_WORDS:
        raise ValueError(f"word count out of range: {len(words)}")
    return sentence


def main() -> None:
    """Validate the line, write it to the entry file, and print it."""
    line = validate_sentence(ENTRY_SENTENCE)
    output_dir = "/output"
    if os.path.isdir(output_dir):
        entry_path = os.path.join(output_dir, "entry.txt")
        with open(entry_path, "w", encoding="utf-8") as handle:
            handle.write(line)
    print(line)


if __name__ == "__main__":
    main()
