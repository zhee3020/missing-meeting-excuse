"""Missing-a-meeting excuse, one sentence, dream edition."""

import os

ENTRY_TEXT = (
    "I joined the meeting in my head, nodded at everything, "
    "and only woke up for the action items."
)


def validate(text: str) -> None:
    assert text.strip(), "blank entry"
    assert len(text.split()) <= 20, "gate: max 20 words"
    assert "\n" not in text, "gate: single line"


def write_entry() -> None:
    validate(ENTRY_TEXT)
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(target_dir, exist_ok=True)
        destination = os.path.join(target_dir, "entry.txt")
        with open(destination, "w", encoding="utf-8") as handle:
            handle.write(ENTRY_TEXT)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY_TEXT)


if __name__ == "__main__":
    write_entry()
