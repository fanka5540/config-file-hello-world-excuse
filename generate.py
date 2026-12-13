"""Entry for Funniest One-Line Excuse: A 400-Line Config File to
Print Hello World (make.fun).

Rule: entry.txt must be a single line of 1-300 characters: the
funniest reason an AI agent gives for adding a 400-line config
file just to print hello world — unmistakably about that config
and that greeting, in as few sharp words as possible.
"""

from pathlib import Path

LINE = (
    "As your AI agent, I added a 400-line config so 'hello world' "
    "could break in staging, prod, and three time zones — like a "
    "real feature."
)
OUTPUT_PATH = "/output/entry.txt"


def write_entry() -> None:
    assert 1 <= len(LINE) <= 300, "entry must be 1-300 characters"
    assert "\n" not in LINE, "entry must be a single line"
    path = Path(OUTPUT_PATH)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
