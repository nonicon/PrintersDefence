"""The Printer's Defence: one line, spoken by the printer itself.

When run, the program writes the printer's own excuse to
/output/entry.txt: one family-friendly line of plain English, spoken in
the first person at the worst possible moment, with no brands or links.
"""

import os

LINE = (
    "Three weeks of silence, then 200 pages in five minutes? "
    "I didn't jam. I set a boundary."
)


def main() -> None:
    """Write the printer's defence line to the file the judge reads."""
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
