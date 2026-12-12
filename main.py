"""One-line BTC close call for the make.fun BTC Tomorrow bounty.

The call is grounded in the live tape on 12 December 2026: BTC was
holding near $47,500 after spot ETFs took in fresh money on a day
when leveraged longs were being flushed out. A bid that absorbs
forced selling is the kind that carries price through the next
round number, so the call looks for a close above $48,000.
"""

import os

CALL = (
    "BTC closes at $48,900 on 13 December: spot ETFs took in $145.8M "
    "while $316M of longs were liquidated — that bid cracks $48,000 "
    "and shorts cover into it."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(CALL)
    print(CALL)


if __name__ == "__main__":
    main()
