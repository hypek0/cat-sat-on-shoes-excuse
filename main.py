# A timed excuse about Miso, cold boots, and being late.
from pathlib import Path


def main():
    fragments = [
        "Sorry, Dana, at 8:47: ",
        "Miso ignored 3 treats and 2 apologies; ",
        "I wore cold boots for 6 minutes; ",
        "now the cat’s late, waiting for me to move.",
    ]
    text = "".join(fragments)
    assert 1 <= len(text) <= 159, len(text)
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
