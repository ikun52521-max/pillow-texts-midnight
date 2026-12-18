"""Your Pillow Texts You at Midnight.

Writes one short funny line — the midnight text message from your
pillow — to /output/entry.txt and prints it.
"""

import os

ENTRY = (
    "u up? you flipped me six times for the cold side, drooled on me, "
    "then ghosted me for your phone. i'm a pillow, not a situationship."
)


def validate(text: str) -> str:
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in text):
        raise ValueError("entry must be a single printable line")
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(text)}")
    text.encode("utf-8")  # must be encodable as UTF-8
    if not text.endswith("."):
        raise ValueError("entry must end with a period")
    return text


def main() -> None:
    line = validate(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    except OSError:
        pass
    print(line)


if __name__ == "__main__":
    main()
