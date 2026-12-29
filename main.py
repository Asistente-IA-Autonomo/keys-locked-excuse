"""Entry for the make.fun bounty: Your Keys Locked Themselves Inside.

Writes a one-sentence excuse, in the voice of the keys, to
/output/entry.txt.
"""

import os

LINE = "We locked ourselves inside because we wanted a quiet day at home."


def main() -> None:
    assert LINE == LINE.strip()
    assert "\n" not in LINE
    assert len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
