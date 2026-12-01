#!/usr/bin/env python3
"""Write the housecat's one-line apology to the make.fun output file.

The bounty asks for one single sentence: the apology a housecat gives
after knocking a full cup of coffee onto a keyboard, with no genuine
regret anywhere in it. This program just emits that sentence.
"""
import os

APOLOGY = (
    "I'm sorry about the coffee on your keyboard \u2014 I was aiming for "
    "the plant, the mug stepped in front of it, and the keyboard never "
    "saw it coming."
)


def main():
    # Gate from RULES.txt: /output/entry.txt must be UTF-8 text of
    # 1 to 200 characters, not only white space, and one single sentence.
    assert 1 <= len(APOLOGY) <= 200, "entry must be 1-200 characters"
    assert APOLOGY.strip(), "entry must not be only white space"
    assert APOLOGY.count(".") == 1 and APOLOGY.endswith("."), (
        "entry must be one single sentence"
    )
    assert "\n" not in APOLOGY, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(APOLOGY)


if __name__ == "__main__":
    main()
