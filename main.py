"""Release Notes From Real Life — make.fun bounty entry.

Writes exactly one changelog line (at most 160 characters) to
/output/entry.txt. The line is a flat, factual release note about an
everyday life bug: the 3 a.m. brain that replays an old argument
instead of sleeping.
"""

import os

# The whole deliverable is this one line: version tag, bug ID, a concrete
# 3:00 a.m. moment, hard numbers, and the punch ("0 times") saved for last.
LINE = (
    "v41.0.3 - BUG-0300: brain still replays a 2019 argument at 3:00 a.m. "
    "with full commentary; snooze pressed 6 times, sleep returned 0 times."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line must be 1-160 chars, got {len(LINE)}"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        # Local fallback for running outside the grading sandbox.
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
