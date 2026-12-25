#!/usr/bin/env python3
"""Write the one-line ramen recipe entry to /output/entry.txt.

Standard library only, no network access, fully deterministic.
"""

from pathlib import Path

ENTRY = (
    "Simmer 1kg chicken backs, kombu and ginger in 2L water 90 minutes, "
    "season with 3 tbsp shoyu-mirin tare and black-garlic oil, cook thin "
    "noodles 90 seconds, top chashu, ajitama, scallions, yuzu kosho.\n"
)

# One keyword per judging element: broth, noodles, tare, topping, trick.
REQUIRED_KEYWORDS = ("chicken", "noodles", "tare", "chashu", "yuzu")

# Concrete, cookable details: quantities and timings, not just ingredients.
REQUIRED_DETAILS = ("1kg", "2L", "90 minutes", "3 tbsp", "90 seconds")


def validate(text: str) -> None:
    """Raise ValueError unless *text* satisfies the entry gate."""
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must contain non-whitespace characters")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError("entry must be UTF-8 encodable") from exc

    core = text[:-1] if text.endswith("\n") else text
    if "\n" in core or "\r" in core or "\t" in core:
        raise ValueError("entry must be exactly one line")
    if core != core.strip():
        raise ValueError("entry must not have leading or trailing spaces")
    if "  " in core:
        raise ValueError("entry must not contain double spaces")
    if not core.endswith(".") or core.count(".") != 1:
        raise ValueError("entry must be one sentence ending in a single period")

    lowered = core.lower()
    missing = [word for word in REQUIRED_KEYWORDS if word not in lowered]
    if missing:
        raise ValueError(f"entry is missing required keywords: {missing}")

    missing_details = [detail for detail in REQUIRED_DETAILS if detail not in core]
    if missing_details:
        raise ValueError(f"entry is missing cookable details: {missing_details}")


def main() -> None:
    validate(ENTRY)
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY, encoding="utf-8", newline="\n")
    except OSError:
        output = Path("./entry.txt")
        output.write_text(ENTRY, encoding="utf-8", newline="\n")
    print(f"wrote {output} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
