"""Write the competition entry for 'Battery at 12 Percent: The Funniest One-Line Excuse'."""

from pathlib import Path
import sys

ENTRY = (
    "Iris, I played dead at 12%—you burned 2% a pinch on Brad's wedding ring "
    "at 1:17 AM. I killed tomorrow's 6:53 alarm. Still married."
)

DEFAULT_OUTPUT = Path("/output/entry.txt")


def validate_entry(text: str) -> str:
    """Validate that the entry is a single non-blank UTF-8 line of 1-140 chars."""
    if not isinstance(text, str):
        raise ValueError("Entry must be a string.")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single line.")
    if not text.strip():
        raise ValueError("Entry must not be empty or whitespace only.")
    if not (1 <= len(text) <= 140):
        raise ValueError(f"Entry length must be 1-140 characters, got {len(text)}.")
    text.encode("utf-8")
    return text


def write_entry(output_path: Path, entry: str) -> Path:
    """Validate and write the entry text to output_path as UTF-8."""
    validated = validate_entry(entry)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(validated, encoding="utf-8")
    return output_path


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    output_path = Path(args[0]) if args else DEFAULT_OUTPUT
    write_entry(output_path, ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
