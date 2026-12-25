"""Entry for: One-Line Cheeseburger Recipe

Writes the one-line entry to /output/entry.txt (150 of at most 160 characters).
Falls back to ./output/entry.txt only where /output cannot be created (local runs).
"""

import os

ENTRY = (
    'Toast a soft bun; smash 45g beef thin, salt it, sear lacy edges, melt American cheese, add pickle, onion, ketchup, mustard; wrap 1 minute to steam.'
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = os.path.join("/output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
