from pathlib import Path

ENTRY = "I stamped LGTM on your 2,000-line PR from my phone in the elevator without opening the diff, so prod gets to do the actual review."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
