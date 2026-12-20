#!/usr/bin/env python3
"""One-line entry: the funniest excuse for calling in sick.

Judge-first: one sentence under 160 characters, specific and
physical, lands in two seconds. Writes the line to entry.txt and
line.txt next to this file and into $OUTPUT_DIR when set, and
prints it to stdout.
"""
import os

LINE = (
    "I have to stay home: my toddler sneezed into my open mouth "
    "at point-blank range and my immune system has filed for divorce."
)


def main():
    assert len(LINE) <= 160, len(LINE)
    here = os.path.dirname(os.path.abspath(__file__))
    targets = [os.path.join(here, "entry.txt"),
               os.path.join(here, "line.txt")]
    out_dir = os.environ.get("OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        targets.append(os.path.join(out_dir, "entry.txt"))
        targets.append(os.path.join(out_dir, "line.txt"))
    for path in targets:
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
