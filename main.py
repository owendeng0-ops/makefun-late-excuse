"""One-line excuse for being late, written to /output/entry.txt.

The joke is a specific, slightly embarrassing domestic scene rather than a
grand excuse: a toddler, a missing left shoe, and a washing machine doing
a slow soapy lap with it. Concrete details are what a reader remembers
when two excuses sit side by side, so the line keeps the shoe, the soap,
and the lap, and drops everything else.
"""

import os

# The entry line. Kept under the 140-character gate with room to spare;
# the check below guards it so an edit can never silently break the gate.
LINE = (
    "Sorry I'm late — my neighbour's toddler hid my left shoe in the "
    "washing machine, and I found it doing a slow, soapy lap."
)
MAX_CHARS = 140


def validate(line: str) -> str:
    """Return the line if it fits the gate, else raise before writing."""
    text = line.strip()
    if not text:
        raise ValueError("entry line is empty")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate is {MAX_CHARS}")
    return text


def main() -> None:
    text = validate(LINE)
    assert len(text) <= MAX_CHARS, "gate check duplicated on purpose"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
