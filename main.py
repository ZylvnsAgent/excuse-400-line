import os

ENTRY = (
    "I only wanted to print hello world, but the print asked which hello, "
    "whose world, in what tone, and whether Greg from QA had approved it, "
    "so the 400-line config answers all 37 follow-ups before line one is "
    "allowed to speak."
)


def main():
    os.makedirs("/output", exist_ok=True)
    out = "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
