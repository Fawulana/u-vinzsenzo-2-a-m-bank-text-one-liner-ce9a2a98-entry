"""Write the 2 A.M. bank-text entry to /output/entry.txt."""

import os

LINE = (
    "It's me, your checking account. At 2:07 AM you bought a $189.99 "
    "life-size cardboard cutout of yourself, leaving $11.43. "
    "Now there are two of you, and neither can pay rent."
)


def main() -> None:
    assert 1 <= len(LINE) <= 179
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
