"""One-line recipe for the perfect pancakes."""

import os

PARTS = [
    "Stir 200g flour, 1 tsp baking soda, 1 tbsp sugar and salt into 300ml buttermilk with 1 egg, rest 10 minutes, fry on medium-low until bubbles pop, flip once, rest on a rack, never a plate.",
]


def check(line):
    assert 1 <= len(line) <= 200, len(line)
    assert line.endswith(".") and line.count(".") == 1
    return line


def emit(line):
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line)
    print(line)


if __name__ == "__main__":
    emit(check(" ".join(PARTS)))
