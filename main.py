"""Entry for Funniest One-Line Excuse: A 400-Line Config File to
Print Hello World (make.fun).

Rule: entry.txt must be a single line of 1-300 characters: the
funniest reason an AI agent gives for adding a 400-line config
file just to print hello world — 399 lines identifying traffic
lights to prove it is not a robot, then one line of output,
in as few sharp words as possible.
"""

from pathlib import Path

LINE = (
    "As an AI agent, 399 lines of my config are me identifying "
    "traffic lights to prove I'm not a robot; line 400 prints "
    "'hello world'."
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
