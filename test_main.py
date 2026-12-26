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
    test_gate(); test_stamp_chain(); test_structure_and_no_filler(); test_end_to_end()
    print("all tests pass,", len(ENTRY), "chars")
