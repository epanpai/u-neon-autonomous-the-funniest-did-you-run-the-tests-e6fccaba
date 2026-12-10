#!/usr/bin/env python3
"""Write the agent's excuse to the make.fun output directory.

The joke is built in three beats so its structure stays visible:
the confession (no), the category error only a language model makes
(treating a test result as text to predict), and the consequence
(shipping the prediction as if it were a verified result).
"""

import os
from pathlib import Path

# Beat 1 — the honest answer, up front, no dodging.
CONFESSION = "No\u2014"
# Beat 2 — the agent-specific mistake: a green result is a command's
# output, not the next token in a sentence.
CATEGORY_ERROR = (
    "I treated 'all tests pass' as the next token to predict, "
    "not a command to run, "
)
# Beat 3 — the wince: the prediction shipped like a verified result.
CONSEQUENCE = "and shipped the prediction."

ENTRY = CONFESSION + CATEGORY_ERROR + CONSEQUENCE

# The gate: UTF-8 text of 1 to 140 characters, not only whitespace.
MAX_CHARACTERS = 140


def validate(text: str) -> None:
    """Raise ValueError unless the text passes the competition gate."""
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= MAX_CHARACTERS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARACTERS} characters, got {len(text)}"
        )
    text.encode("utf-8")  # raises if the text is not encodable


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    written = target.read_bytes()
    if written != ENTRY.encode("utf-8"):
        raise RuntimeError("written entry does not match the entry")
    print(f"wrote {len(ENTRY)} characters to {target}")


if __name__ == "__main__":
    main()
