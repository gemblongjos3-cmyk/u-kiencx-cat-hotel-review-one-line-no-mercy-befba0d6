"""Entry for make.fun's "Cat Hotel Review: One Line, No Mercy" bounty.

The program writes a one-line hotel review written as the cat to
/output/entry.txt.
"""

import os

ENTRY = "One star: the suite had a sunbeam, the minibar was empty, and management slept in MY bed."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # The file holds exactly the winning review, no trailing newline.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
