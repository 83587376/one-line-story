#!/usr/bin/env python3
"""make.fun - One Line, One Whole Story
Writes the approved one-line story to /output/entry.txt (1-240 chars).
"""
from pathlib import Path

STORY = "He carved his dead wife's name into every tombstone, until one day, a tombstone appeared with his own name on it."

def main():
    out = Path(__file__).resolve().parent / "output" / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(STORY, encoding="utf-8")
    print(f"Wrote {len(STORY)} chars to {out}")
    print(STORY)

if __name__ == "__main__":
    main()
