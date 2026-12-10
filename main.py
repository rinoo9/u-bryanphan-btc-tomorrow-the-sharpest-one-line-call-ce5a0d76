"""BTC Tomorrow entry: write one exact price call to /output/entry.txt.

Deterministic: the same sentence is written on every run, so the two
grader runs produce byte-identical output.
"""

import os

ENTRY = "BTC closes at $52,400 on 11 December as a soft November CPI print and a second straight $418M spot ETF inflow day push it through the $52,000 resistance."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
