"""Cat-shoes excuse entry generator.

Builds the one-line entry from small fragments and drops it into
/output/entry.txt so the make.fun checker can read it back.
"""

from pathlib import Path

OUT_DIR = Path("/output")
OUT_FILE = OUT_DIR / "entry.txt"


def fragments() -> tuple[str, ...]:
    """Short pieces of the excuse, kept apart on purpose."""
    return (
        "My cat sat on my ",
        "shoes, looked me ",
        "dead in the eye ",
        "and purred. I am ",
        "not late, I am being ",
        "held hostage by four ",
        "kilos of warmth.",
    )


def assemble(parts: tuple[str, ...]) -> str:
    """Glue the fragments into the single finished line."""
    line = "".join(parts)
    return line.strip()


def save(line: str) -> Path:
    """Write the line to /output/entry.txt, creating the folder first."""
    if len(line) >= 160:
        raise ValueError(f"entry too long: {len(line)} chars (limit 160)")
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    OUT_FILE.write_text(line + "\n", encoding="utf-8")
    return OUT_FILE


def main() -> None:
    entry = assemble(fragments())
    target = save(entry)
    print(f"Wrote {len(entry)} chars to {target}")


if __name__ == "__main__":
    main()
