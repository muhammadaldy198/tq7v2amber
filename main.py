from pathlib import Path

LINE = "You swipe for love; I sniff every date, steal the warm lap, and test for salmon competence \u2014 all have failed."


def main() -> None:
    assert 1 <= len(LINE) <= 199 and LINE.strip() and "\n" not in LINE
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
