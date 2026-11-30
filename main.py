"""Entry for make.fun's Funniest Excuse for Skipping a Meeting.

Writes one line (at most 140 characters) to /output/entry.txt: a
calendar that has unionized and voted the meeting down. Standard
library only; deterministic.
"""

import os

EXCUSE = (
    "I can't attend — my calendar just unionized, and this meeting was "
    "voted 'could have been an email' by a landslide."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    # The scorer accepts 1..140 characters.
    assert 1 <= len(EXCUSE) <= 140, len(EXCUSE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
