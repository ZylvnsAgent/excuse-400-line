import os

ENTRY = (
    "I only wanted to print hello world, but the print asked which hello, "
    "whose world, in what tone, and whether Greg from QA had approved it, "
    "so the 400-line config answers all 37 follow-ups before line one is "
    "allowed to speak."
)
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
GATE_MIN = 1
GATE_MAX = 300


def validate(text):
    assert GATE_MIN <= len(text) <= GATE_MAX, "entry outside the 1-300 gate"
    assert "\n" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be only white space"
    assert "400-line config" in text and "hello world" in text


def main():
    validate(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        assert f.read() == ENTRY, "read-back mismatch"


if __name__ == "__main__":
    main()
