#!/usr/bin/env python3
"""One Line: The Christmas Tree's Complaint on Christmas Morning.

Writes the tree's single complaint line to /output/entry.txt.
Standard library only; no third-party packages needed.
"""

import os

LINE = (
    "They fixed my star crooked, pinned medals I never asked for, "
    "and by breakfast wonder why I droop \u2014 I have held this pose, "
    "unwatered, since November."
)


def main():
    # The output directory is /output in the grader sandbox; OUTPUT_DIR
    # lets a local clean test point it at a scratch directory instead.
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print("wrote %s (%d characters)" % (path, len(LINE)))


if __name__ == "__main__":
    main()
