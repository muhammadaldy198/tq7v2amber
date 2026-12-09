import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FINAL = "You swipe for love; I sniff every date, steal the warm lap, and test for salmon competence \u2014 all have failed."
INCUMBENT = "You work eighty hours a week so I can nap eighty-four: the math is finally a life choice I endorse."


def test_clean_run_gate():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    result = subprocess.run([sys.executable, str(ROOT / "main.py")], capture_output=True, text=True, timeout=30)
    assert result.returncode == 0, result.stderr
    raw = out.read_bytes()
    text = raw.decode("utf-8")
    assert text == FINAL
    assert "\n" not in text
    assert 1 <= len(text) <= 199
    assert text.strip()
    assert text != INCUMBENT


if __name__ == "__main__":
    test_clean_run_gate()
    print("test_clean_run_gate PASS len=", len(FINAL.encode("utf-8").decode("utf-8")), "bytes=", len(FINAL.encode("utf-8")))
