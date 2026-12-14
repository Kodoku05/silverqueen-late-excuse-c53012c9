"""Write one short excuse for being late."""

from pathlib import Path


EXCUSE = (
    "Sorry, running 10 late: my toddler hid my car keys in his toy oven. "
    "He says I should've waited until I heard the ding."
)


def main():
    assert 1 <= len(EXCUSE) <= 140 and EXCUSE.strip()
    assert "\n" not in EXCUSE and "\r" not in EXCUSE
    try:
        output = Path("/output")
        output.mkdir(parents=True, exist_ok=True)
        (output / "entry.txt").write_text(EXCUSE, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(EXCUSE, encoding="utf-8")
    print(EXCUSE)
    print(f"Characters: {len(EXCUSE)}")


if __name__ == "__main__":
    main()
