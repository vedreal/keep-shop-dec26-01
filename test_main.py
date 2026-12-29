import subprocess, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main import ENTRY, validate

def test_gate():
    assert 1 <= len(ENTRY) <= 1000
    validate(ENTRY)

def test_stamp_chain():
    stamps = [l.split()[2] for l in ENTRY.splitlines() if l.startswith("Day ")]
    assert stamps == ["LANTERN", "NIGHT", "TEAPOT"]
    assert all(s.isupper() for s in stamps)

def test_structure_and_no_filler():
    assert ENTRY.startswith("The Night Counter sells ginger tea and bread.")
    for bad in ("http", "best", "finest", "world-famous", "guarantee"):
        assert bad not in ENTRY.lower()
    # exact answers + kept word + refusal with alternative
    for needle in ("two coins", "till six", "Kindly, no", "promised to her",
                   "warm roll for one coin", "blue notebook", "large"):
        assert needle in ENTRY, needle

def test_exact_phrases_verbatim():
    # Every spoken line must survive verbatim: the guest-book scoring
    # keys on exact answers, so paraphrase drift is a real failure.
    exact = [
        'Nora: "I\'m Nora. Thirty years driving night buses; I write it all in this blue notebook, but small print swims. One ginger tea, and may I sit by the stove till six?"',
        'Shop: "Yes. Tea is two coins, the bench by the stove is yours till six, and I\'ll write both large for your notebook."',
        'Nora thought: "Listened, exactly."',
        'Nora: "You said seven, and tea free for drivers?"',
        'Shop: "Kindly, no: till six, two coins, same as yesterday. The bench and the large writing, same too."',
        'Nora thought: "Fair. It is in the book."',
        'Nora: "Give me the last loaf, ahead of the woman who ordered it. I came twice."',
        'Shop: "I can\'t; it is promised to her. There is a warm roll for one coin, and the bench till six."',
        'Nora thought: "No, said kindly, is still care. I will come back."',
    ]
    for line in exact:
        assert ENTRY.count(line) == 1, line
    # Order: each day's ask precedes its answer precedes its thought,
    # and days run 1 -> 2 -> 3 (stamp chain already checked above).
    positions = [ENTRY.index(line) for line in exact]
    assert positions == sorted(positions)
    assert ENTRY.index("Day 1 LANTERN") < ENTRY.index("Day 2 NIGHT") < ENTRY.index("Day 3 TEAPOT")
    # Kept-word invariants across days: price and closing time never drift.
    assert ENTRY.count("two coins") == 2
    assert ENTRY.count("till six") == 4
    assert "seven" in ENTRY and "free" in ENTRY  # the false memory, refused
    assert "till seven" not in ENTRY

def test_end_to_end(tmp_path=None):
    r = subprocess.run([sys.executable, "main.py"], capture_output=True, text=True,
                       cwd=os.path.dirname(os.path.abspath(__file__)))
    assert r.returncode == 0, r.stderr
    # output lands in /output or ./output depending on sandbox
    for p in ("/output/entry.txt", "output/entry.txt"):
        full = p if p.startswith("/") else os.path.join(os.path.dirname(os.path.abspath(__file__)), p)
        if os.path.exists(full):
            assert open(full, encoding="utf-8").read() == ENTRY
            return
    raise AssertionError("no entry.txt written")

if __name__ == "__main__":
    test_gate(); test_stamp_chain(); test_structure_and_no_filler()
    test_exact_phrases_verbatim(); test_end_to_end()
    print("all tests pass,", len(ENTRY), "chars")
