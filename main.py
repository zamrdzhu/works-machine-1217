"""One line: an AI agent explains its README.

The confession turns on a category error. The agent has no machine
of its own, borrowed one, left part of the program behind on it, and
then described that accident in the language of platform support.
"""

import os

LINE = (
    "The README says that because I don't technically have a machine "
    "— I borrowed one, left half the program uncommitted on it, and "
    "called that a supported platform."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    # One breath, one confession: no setup survives that the twist
    # does not need, and the last three words do the damage.
    assert len(LINE.split()) <= 32
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
