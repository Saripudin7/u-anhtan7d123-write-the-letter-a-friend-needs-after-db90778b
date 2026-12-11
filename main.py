"""Write the letter a friend needs after their first crypto mistake.

Writes one short, warm letter to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Python 3, standard library only, no
network. Fully deterministic: the same letter, byte for byte, on every
run.
"""

import os

LETTER = (
    "Dear friend,\n"
    "\n"
    "I know that sick feeling \u2014 refreshing the price, wishing you could "
    "undo one tap. I've been there. The money hurts, but the worst part is "
    "the voice saying you're stupid for trying. You're not.\n"
    "\n"
    "Here's the one thing I learned the hard way: never put in money you "
    "need to live on. If losing it keeps you up at night, it was too much "
    "\u2014 not because you're weak, but because that money already had a job.\n"
    "\n"
    "You didn't lose your judgment. You paid for a lesson most people pay a "
    "lot more for. Next time, start small. Keep the money you live on far "
    "away from the money you risk.\n"
    "\n"
    "You're still you. This doesn't get to be the end of your story.\n"
    "\n"
    "\u2014 A friend who's been there\n"
)


def validate_entry(text: str) -> str:
    """Gate: 1 to 700 characters, not only white space, valid UTF-8."""
    if not 1 <= len(text) <= 700:
        raise SystemExit(f"entry is {len(text)} characters, must be 1-700")
    if not text.strip():
        raise SystemExit("entry is only white space")
    text.encode("utf-8")
    return text


def main() -> None:
    text = validate_entry(LETTER)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} characters)")


if __name__ == "__main__":
    main()
