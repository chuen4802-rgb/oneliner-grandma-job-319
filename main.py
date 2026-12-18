"""Explain a modern job to Grandma in one line."""

import os

ENTRY = (
    "I'm an influencer: companies pay me to hold their soap by my face "
    "and act amazed it smells nicer than your roses."
)


def main() -> None:
    # Gate checks: one sentence, at most 25 words, at most 200 characters.
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1
    assert len(ENTRY.split()) <= 25
    assert len(ENTRY) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)
    print(f"{len(ENTRY.split())} words, {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
