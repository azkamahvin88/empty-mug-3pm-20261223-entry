"""Empty Mug, 3 PM: One Text, 160 Characters — make.fun entry.

Writes the single judged text message to /output/entry.txt.
The text is 158 characters, inside the 160-character limit.
"""

from pathlib import Path

TEXT = (
    "3pm. Your mug, empty since 9. My label says 'refill as needed,' "
    "so I called your mother. She said you never call, you never "
    "refill. Dose me before she visits."
)


def main() -> None:
    assert len(TEXT) <= 160, len(TEXT)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
