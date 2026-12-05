#!/usr/bin/env python3
"""Write the one-pan omelette recipe to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "One pan, one perfect omelette, about 3 minutes. "
    "Crack 2 eggs with 1 tbsp cold milk and a pinch of salt; whisk hard 20s until silky. "
    "Medium heat: melt 1 tsp butter 30s until it foams and smells nutty. "
    "Pour, tilt, and swirl 45s so the custard sets at the edges and stays tender in the center. "
    "Scatter 2 tbsp sharp cheddar and a shower of chives, fold in 10s, rest 10s off the flame, plate golden."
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
