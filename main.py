#!/usr/bin/env python3
"""Writes the guest book of one small shop to /output/entry.txt.

Three days, stamp chain LANTERN -> NIGHT -> TEAPOT (each stamp starts
with the last letter of the one before). Stdlib only, deterministic.
"""
import os

ENTRY = """The Night Counter sells ginger tea and bread.
Day 1 LANTERN
Nora: "I'm Nora. Thirty years driving night buses; I write it all in this blue notebook, but small print swims. One ginger tea, and may I sit by the stove till six?"
Shop: "Yes. Tea is two coins, the bench by the stove is yours till six, and I'll write both large for your notebook."
Nora thought: "Listened, exactly."
Day 2 NIGHT
Nora: "You said seven, and tea free for drivers?"
Shop: "Kindly, no: till six, two coins, same as yesterday. The bench and the large writing, same too."
Nora thought: "Fair. It is in the book."
Day 3 TEAPOT
Nora: "Give me the last loaf, ahead of the woman who ordered it. I came twice."
Shop: "I can't; it is promised to her. There is a warm roll for one coin, and the bench till six."
Nora thought: "No, said kindly, is still care. I will come back."
"""


def validate(text):
    assert 1 <= len(text) <= 1000, len(text)
    assert text.strip()
    stamps = []
    for line in text.splitlines():
        parts = line.split()
        if len(parts) == 3 and parts[0] == "Day":
            stamps.append(parts[2])
    assert len(stamps) == 3, stamps
    for prev, cur in zip(stamps, stamps[1:]):
        assert cur[0] == prev[-1], (prev, cur)
    assert text.count("Nora:") == 3
    assert text.count("Shop:") == 3
    assert text.count("Nora thought:") == 3
    return text


def main():
    text = validate(ENTRY)
    out = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        out = os.path.join("output", "entry.txt")
        os.makedirs("output", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {out}: {len(text)} chars")


if __name__ == "__main__":
    main()
