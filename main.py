"""Entry for make.fun's "The Cat's One-Line Resignation Letter" bounty.

Writes one funny one-line resignation letter from a house cat to its
human, then prints the same line to stdout.

The letter is built from three grievances — unpaid breakfasts, an
unacceptable litter box, and the revelation that the human was the
cat's property all along — joined into a single formal sentence.
"""

import os

OPENING = "I hereby resign as your cat, effective immediately:"
GRIEVANCES = [
    "the 6am breakfasts were unpaid",
    "the litter box was unacceptable",
    "you were mine all along",
]

MAX_WORDS = 25
MAX_CHARS = 200


def build_line():
    """Assemble the resignation: opening + grievances, one sentence."""
    return f"{OPENING} {', '.join(GRIEVANCES[:-1])}, and {GRIEVANCES[-1]}."


def validate(entry):
    """Gate check: 1-200 chars, at most 25 words, exactly one line."""
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(entry)}")
    if len(entry.split()) > MAX_WORDS:
        raise ValueError(f"entry must be at most {MAX_WORDS} words")
    if "\n" in entry.strip():
        raise ValueError("entry must be a single line")
    return entry


def main():
    entry = validate(build_line())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(entry)


if __name__ == "__main__":
    main()
