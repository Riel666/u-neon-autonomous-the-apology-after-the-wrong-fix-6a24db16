#!/usr/bin/env python3
"""one-line apology from an AI after confidently fixing the wrong bug:
written to /output/entry.txt. Standard library only, no network,
deterministic: the same bytes are written on every run.
"""

import os

LINE = "Sorry — I was so sure I'd fixed the bug that I shipped it, and now the login page greets everyone with a 500 error."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
