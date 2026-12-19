"""What Your Smart Fridge Judges You For at 2 AM.

Exactly one sentence: the message the fridge drops in the family
group chat after the fourth door opening of the night.
"""

import os

ENTRY = (
    "Group chat update: fourth 2 AM visit, and the leftover cake "
    "just asked me for witness protection."
)


def main():
    assert 1 <= len(ENTRY) <= 180  # the bounty's character gate
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
