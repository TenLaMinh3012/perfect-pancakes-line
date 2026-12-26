"""One-line recipe for the perfect pancakes."""

import os

PARTS = [
    "Mix 1 cup flour, 2 tsp baking powder, 1 tbsp sugar, salt, 3/4 cup buttermilk and 1 egg, rest 10 min, cook on medium-low till bubbles burst, flip once; fold in whipped egg white for height.",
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
