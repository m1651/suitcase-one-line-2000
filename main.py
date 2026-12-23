"""One line from a suitcase after the trip.

Writes a single deadpan line, in the suitcase's own voice, to
/output/entry.txt as UTF-8 text.
"""

import os

LINE = (
    "Six days by the door, still zipped around your dirty "
    "laundry. We've had time to think."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    """Write the suitcase's one line to the output file."""
    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
