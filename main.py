#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins — entry writer.

Writes a single original roast line (100 chars, limit 160) to
/output/entry.txt. Deterministic, stdlib only, no network, no input.
"""

import os

ENTRY = (
    "Our fully autonomous agent worked all night, then woke me at 3am "
    "to ask permission to send an email."
)


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
