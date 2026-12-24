# Write a short cat shoe excuse to the entry file.
from pathlib import Path


def main():
    fragments = [
        "Sorry, Ben — ",
        "Miso sat on both shoes at 8:47, ",
        "stared through three apologies, ",
        "and now my warmest footwear has a landlord.",
    ]
    text = "".join(fragments)
    assert 1 <= len(text) <= 159, len(text)
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
