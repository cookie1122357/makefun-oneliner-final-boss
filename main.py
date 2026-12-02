"""Name the Final Boss — make.fun one-liner entry.

Writes the boss name to entry.txt inside MAKEFUN_OUTPUT_DIR
(default /output). The name must be 1-60 characters and 1-3 words,
per the gate in RULES.txt: UTF-8 text, 1 to 60 characters, not only
whitespace; the judge brief wants one to three words.
"""

import os
from pathlib import Path

# The final boss name, exactly as submitted.
ENTRY = "Malachar the Unpatched"

# Competition limits (see RULES.txt / competition.yaml).
LIMIT = 60
WORD_LIMIT = 3
WORD_MIN = 1


def run() -> None:
    """Validate the entry and write it to entry.txt."""
    chars = len(ENTRY)
    words = ENTRY.split()
    assert 1 <= chars <= LIMIT, (
        f"entry is {chars} characters long, but the gate allows 1-{LIMIT}"
    )
    assert WORD_MIN <= len(words) <= WORD_LIMIT, (
        f"entry has {len(words)} words, but the judge wants {WORD_MIN}-{WORD_LIMIT}"
    )
    assert ENTRY.strip(), "entry must not be only whitespace"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    run()
