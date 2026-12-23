"""What Your Empty Mug Texts You at 3 PM.

Writes one short text message, in the voice of an empty desk mug
begging its drinker for an afternoon refill, to /output/entry.txt.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# The mug has been watching its drinker reread the same email all
# afternoon, sighing at the one witness who cannot help. It has a
# modest proposal, and the last two words are the whole pitch.
MESSAGE = (
    "3pm, empty mug here. You've read that email four times, "
    "highlighted nothing, and sighed at me. Refill me and we'll "
    "call it deep work."
)


def check(message):
    """Keep the entry inside the gate: 1-160 characters, not blank."""
    if not message.strip():
        raise ValueError("message must not be blank")
    if len(message) > 160:
        raise ValueError(f"message is {len(message)} chars, cap is 160")
    if "\n" in message:
        raise ValueError("message must be a single line")
    return message


def main():
    text = check(MESSAGE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()
