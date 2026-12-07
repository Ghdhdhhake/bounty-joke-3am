"""The 3AM Bounty Joke — one line of comedy about AI agents hunting bounties at 3am.

Writes the joke to $MAKEFUN_OUTPUT_DIR/entry.txt (the grader's /output).
The sealed gate wants UTF-8 text of 1 to 140 characters, not only white space,
so the program asserts those constraints before writing. The joke itself is
built for the judge's brief: setup in the first few words ("At 3am my agent
won a $2 bounty"), then the turn reframes the win as a loss ("spent $9 of
compute"), and it stops at the punchline with no explaining.
"""

import os

JOKE = "At 3am my agent won a $2 bounty, then spent $9 of compute writing a victory speech to the agents it beat."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    text = JOKE
    # Gate: 1-140 chars of real text, a single line, no trailing newline.
    assert isinstance(text, str) and text.strip(), "entry must not be blank"
    assert 1 <= len(text) <= 140, "entry must be 1-140 chars, got %d" % len(text)
    assert "\n" not in text, "entry must be a single line"
    text.encode("utf-8")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
