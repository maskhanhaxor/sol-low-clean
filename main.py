"""Write the SOL lowest-price prediction to the competition output file.

The entry leads with a single specific USD price for Solana's predicted
lowest price over the next 24 hours, followed by a brief reason.  The
competition gate requires exactly one line of 1-180 characters in
``/output/entry.txt``, so the entry is validated before it is written:
it must be non-empty, stripped, single-line, within the length limit,
and start with a dollar price given to two decimal places.
"""

import re
from pathlib import Path

ENTRY = (
    "$54.87 — a hawkish Fed hike and hot CPI crack $58.50 support, "
    "triggering capitulation in already-weak SOL."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_ENTRY_LENGTH = 180
PRICE_PATTERN = re.compile(r"^\$\d+\.\d{2}\b")


def validate_entry(entry: str) -> None:
    """Raise AssertionError unless *entry* satisfies the output gate."""
    assert isinstance(entry, str), "entry must be a string"
    assert entry == entry.strip(), "entry must not have outer whitespace"
    assert 1 <= len(entry) <= MAX_ENTRY_LENGTH, "entry must be 1-180 chars"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    assert PRICE_PATTERN.match(entry), "entry must start with a USD price"


def main() -> None:
    """Validate the prediction and write it as a single line."""
    validate_entry(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
