# SPDX-License-Identifier: MIT
"""One grumble from the fridge at 2 AM."""

from pathlib import Path

LINE = (
    "2 a.m. again: barefoot, you interrogate my pickles like they hid a cake, "
    "then shut my door on the empty cheese wrapper."
)


def main() -> None:
    assert 1 <= len(LINE) <= 139, len(LINE)
    assert "\n" not in LINE
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        local = Path("output/entry.txt")
        local.parent.mkdir(parents=True, exist_ok=True)
        local.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
