# SPDX-License-Identifier: MIT
"""The Friday Ship Lie-Off — make.fun entry.

Writes one line (1-140 chars): the most convincing lie a developer
tells themselves right before shipping on a Friday, to /output/entry.txt.
"""

import os

LINE = (
    "It's Friday, the tests are green, and if it breaks, Monday-me is "
    "a different person with a different problem."
)
# Gate: sealed scorer wants UTF-8 text of 1-140 chars, not only whitespace.
assert 1 <= len(LINE) <= 140, "gate: entry must be 1-140 characters"
assert LINE.strip() == LINE and "\n" not in LINE, "gate: entry is one line"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
