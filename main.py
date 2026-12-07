from pathlib import Path

ENTRY = "Read line 47 back to me slowly — if user.is_admin or True: — and tell me who exactly that check was supposed to keep out."


def main() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
