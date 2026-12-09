#!/usr/bin/env python3
"""The One-Sentence Debugging Rule — make.fun entry.

Writes exactly one debugging rule to entry.txt. Standard library only,
deterministic, no network, no randomness, reads nothing outside the repo.
"""

import os
import re
from pathlib import Path

RULE = (
    "Before theorizing, bisect: find the last commit where it worked, and "
    "the bug is hiding somewhere in the diff since then."
)


def validate(rule: str) -> None:
    """Fail loudly instead of silently writing an invalid entry.

    Mirrors the sealed gate in RULES.txt: UTF-8 text of 1 to 200 characters,
    not only white space, exactly one sentence. A rule that breaks the gate
    must never reach /output/entry.txt as if it were valid.
    """
    if not 1 <= len(rule) <= 200:
        raise ValueError(f"rule is {len(rule)} characters, gate allows 1-200")
    if not rule.strip():
        raise ValueError("rule is only white space")
    body = rule.strip().rstrip(".!?")
    if re.search(r"[.!?](\s|$)", body):
        raise ValueError("rule is not a single sentence")


def main() -> None:
    validate(RULE)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    output_path = Path(output_dir) / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(RULE, encoding="utf-8")


if __name__ == "__main__":
    main()
