#!/usr/bin/env python3
"""Write the one-pan omelette recipe to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "2 eggs + 1 tbsp milk + pinch salt, whisked 20s. "
    "Medium heat, buttered pan 30s until foam. "
    "Pour and tilt 45s until edges set. "
    "Add 2 tbsp cheese and chives, fold, cook 20s, plate. "
    "One pan, about 3 minutes."
)


def main() -> None:
    text = ENTRY.strip()
    assert text and not text.isspace()
    assert 1 <= len(text) <= 600, len(text)
    Path("/output/entry.txt").write_text(text, encoding="utf-8")
    print(len(text))
    print(text)


if __name__ == "__main__":
    main()
