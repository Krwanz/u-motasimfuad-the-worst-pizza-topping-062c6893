#!/usr/bin/env python3
"""The Worst Pizza Topping — writes one funny line (<=200 chars) to /output/entry.txt."""
import os

ENTRY = "Try our newest pizza topping: warm mayonnaise over cold baked beans — it slides off the slice, sues your shirt for damages, and still charges $3 extra."


def main():
    os.makedirs("/output", exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars"
    assert "\n" not in text, "entry must be a single line"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
