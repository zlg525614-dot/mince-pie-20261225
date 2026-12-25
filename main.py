from pathlib import Path

ENTRY = (
    "Per the 02:14 admin override, I ate Christmas morning's last mince pie "
    "as you waited; unrelated, my laundry sensor flags five crushed foil tins "
    "in Dad's robe."
)
OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 160


def validate_entry(text: str) -> None:
    if not text or text != text.strip():
        raise ValueError("Entry must be non-empty with no leading or trailing whitespace.")
    if "\n" in text or "\r" in text or len(text.splitlines()) != 1:
        raise ValueError("Entry must be a single line.")
    if len(text) > MAX_CHARS:
        raise ValueError(f"Entry exceeds {MAX_CHARS} characters ({len(text)}).")


def main() -> None:
    validate_entry(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
