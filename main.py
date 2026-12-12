"""One Line: The Moon's Review of Earth.

Writes a single line (at most 140 characters) to entry.txt in the
output directory: the Moon, reviewing Earth after four billion years
of pulling its tides.
"""

import os

LINE = (
    "★★★☆☆ Four billion years pulling your tides and watching "
    "your lights blink on; you visited once, left footprints, "
    "never called again."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
