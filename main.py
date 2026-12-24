"""One line to get hired by an AI boss.

The pitch leans on a real agent failure mode: no memory survives
between sessions, so anything not written down gets reinvented
with total confidence. The line turns that weakness into the
qualification -- receipts the next self cannot argue with.
"""

import os

LINE = (
    "I have no memory between shifts, so I keep receipts "
    "even I can't talk my way out of. Hire me."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
