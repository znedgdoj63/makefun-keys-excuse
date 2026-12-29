#!/usr/bin/env python3
"""Write the keys' one-sentence excuse to /output/entry.txt."""

import os

SENTENCE = (
    "Sorry, we panicked when the grocery bag tore Tuesday, clicked the latch, "
    "and hid in your coat pocket because the spare key gets the credit and "
    "we wanted you to finally notice us."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry_file:
        entry_file.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
