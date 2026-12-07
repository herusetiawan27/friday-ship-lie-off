from pathlib import Path

ENTRY = (
    "It's just a one-line change, the tests are green, and I'll be watching "
    "my phone all weekend anyway."
)


def revised_entry() -> str:
    # Revision (pass 2, after kit check): one physical line, no stray spacing.
    text = " ".join(ENTRY.split())
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry length {len(text)} outside 1..140")
    return text


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(revised_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
