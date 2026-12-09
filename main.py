"""Best Excuse Wins — one line, one excuse for a missed deadline.

Writes a single sentence to /output/entry.txt.
No network, no arguments, deterministic.
"""

import os

EXCUSE = (
    "My work was ready on time, but my laptop sent it to the printer, "
    "and the printer has been out of ink since 2019."
)


def main() -> None:
    # Gate from the bounty: the entry must be 1-140 UTF-8 characters.
    assert 1 <= len(EXCUSE.encode("utf-8")) <= 140, len(EXCUSE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
