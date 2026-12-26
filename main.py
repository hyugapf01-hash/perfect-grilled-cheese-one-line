#!/usr/bin/env python3
"""One-line recipe for the perfect grilled cheese sandwich."""
import os

LINE = (
    "Mayo edge-to-edge on thick sourdough dusted with Parmesan, grated "
    "sharp cheddar and Gruyère inside, low and slow 3 minutes a side "
    "till deep gold, rest 60 seconds, slice diagonally."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        pass  # local run without a writable /output; harness provides it
    print(LINE)


if __name__ == "__main__":
    main()
