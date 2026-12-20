import os
from pathlib import Path

ENTRY = (
    "Sorry, all three of my reminders attended the meeting; "
    "I was the only no-show."
)


def main() -> None:
    words = ENTRY.split()
    if not 1 <= len(ENTRY) <= 150 or "\n" in ENTRY or len(words) > 20 or not ENTRY.endswith("."):
        raise ValueError("entry must be one sentence of at most 20 words")
    output_path = Path(os.environ.get("ENTRY_OUT", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
