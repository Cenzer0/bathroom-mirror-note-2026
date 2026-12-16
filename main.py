# SPDX-License-Identifier: MIT
"""The Funniest One-Line Note You'd Stick on a Bathroom Mirror.

Writes one short bathroom-mirror note to entry.txt inside
$MAKEFUN_OUTPUT_DIR (default /output). Standard library only.
"""

import os

NOTE = (
    "Morning, love \u2014 you're doing better than you think. "
    "Also, the toothpaste on your chin is stealing the whole scene."
)


def main():
    # Gate: UTF-8 text, 1 to 140 characters, not only white space.
    assert "\n" not in NOTE and "\r" not in NOTE
    assert 1 <= len(NOTE) <= 140, len(NOTE)
    assert NOTE.strip()
    # Revision: also honour OUTPUT_DIR when MAKEFUN_OUTPUT_DIR is unset.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "OUTPUT_DIR", "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(NOTE + "\n")


if __name__ == "__main__":
    main()
