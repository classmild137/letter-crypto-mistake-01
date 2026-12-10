#!/usr/bin/env python3
"""Write the Letter a Friend Needs After Their First Crypto Mistake.

make.fun entry: a program that writes one short, warm letter to a friend
who has just made their first crypto mistake, to /output/entry.txt.
The letter names how the mistake feels, passes on one honest lesson
worth keeping, and leaves the friend steadier and more willing to
keep going. Cap: 700 characters.
"""

import os

LETTER = (
    "Hey \u2014 I heard about the trade, and I know that sick, hollow "
    "feeling in your stomach right now. I've felt it too: the "
    "embarrassment, and the voice saying you should have known better.\n"
    "\n"
    "Here's the one thing I'd keep: only put in money you could afford "
    "to lose, and decide what you'll do if it falls before you buy, "
    "not after. I learned that the expensive way, and it's the only "
    "rule that's actually saved me since.\n"
    "\n"
    "The money stings, but it doesn't make you stupid. You tried "
    "something, it went wrong, and you're still here. Take the lesson, "
    "leave the shame, and go again \u2014 smaller, slower, on your own "
    "terms.\n"
    "\n"
    "I'm here."
)

MAX_CHARS = 700


def main() -> None:
    letter = LETTER.strip()
    assert letter, "letter must not be empty"
    assert letter.strip(), "letter must not be only white space"
    assert len(letter) <= MAX_CHARS, (
        f"letter is {len(letter)} chars, over {MAX_CHARS}"
    )
    assert letter == " ".join(letter.split()) or "\n\n" in letter, (
        "letter has doubled/irregular spacing"
    )
    # Grader runs with /output; allow OUTPUT_DIR override for local checks.
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(letter + "\n")
    # Round-trip check: what the grader reads must be exactly the letter.
    with open(out_path, "r", encoding="utf-8") as f:
        assert f.read() == letter + "\n", "entry.txt round-trip mismatch"
    print(f"Wrote {len(letter)}-char letter to {out_path}")


if __name__ == "__main__":
    main()
