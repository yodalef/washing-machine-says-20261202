# Entry for "The Funniest Thing Your Washing Machine Would Say" — a make.fun one-liner.
import os

TEXT = "I have spun at 1,400 rpm for this family for six years, and the one time I keep a single sock as payment, I am 'broken' and 'stealing'."
LIMIT = 280


def entry() -> str:
    text = TEXT.strip()
    assert text, "washing machine line must not be empty"
    assert len(text) <= LIMIT, "washing machine line is over the 280 character limit"
    return text


def main() -> None:
    text = entry()
    targets = {"/output/entry.txt"}
    base = os.environ.get("OUTPUT_DIR")
    if base:
        targets.add(os.path.join(base, "entry.txt"))
        targets.add(os.path.join(base, "output", "entry.txt"))
    for path in sorted(targets):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
