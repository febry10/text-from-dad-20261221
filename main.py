#!/usr/bin/env python3
"""Text From Dad — writes one short dad text reply to /output/entry.txt.

Single file, stdlib only. Deterministic: the same line every run.
"""

import os

LINE = (
    'Text me when you get there. And no, "k" is not a text. '
    "I raised you better than that. Full sentences, kiddo."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
