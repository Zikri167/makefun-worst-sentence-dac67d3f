from pathlib import Path

ENTRY_TEXT = (
    "You set qty_unit='g' on your 6 kg saffron request at $2,000/kg, "
    "so line 417 billed the $12,000 order for $12."
)


def main() -> None:
    output_dir = Path("/output")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        target = output_dir / "entry.txt"
        target.write_text(ENTRY_TEXT, encoding="utf-8")
    except OSError:
        fallback = Path(__file__).resolve().parent / "entry.txt"
        fallback.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
