"""Last Cookie Excuse — make.fun entry.

Writes one funny excuse line (at most 120 characters) for eating
the last Christmas cookie to /output/entry.txt.
Deterministic, standard library only, no network.
"""

import os

LINE = (
    "It stared at me like it knew my New Year's resolution, "
    "so I ate the witness before Christmas dinner."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
