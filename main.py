"""Write one short late-for-work text message to the output file."""

from pathlib import Path


MESSAGE = (
    "Boss, sorry \u2014 I dreamed I already did standup, gave a brilliant "
    "update, then woke two hours late. Real me is sprinting in now."
)


def main() -> None:
    words = MESSAGE.split()
    assert 1 <= len(words) < 25, len(words)
    assert 1 <= len(MESSAGE) <= 180, len(MESSAGE)
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(MESSAGE + "\n", encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(MESSAGE + "\n", encoding="utf-8")
    print(MESSAGE)


if __name__ == "__main__":
    main()
