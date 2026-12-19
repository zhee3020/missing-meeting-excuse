import os

ENTRY = "I joined the meeting in my head, nodded at everything, and only woke up for the action items."


def validate(text):
    assert text.strip(), "entry must not be blank"
    assert len(text.split()) <= 20, "entry must be at most 20 words"
    assert "\n" not in text, "entry must be one line"


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
