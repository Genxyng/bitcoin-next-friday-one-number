"""Writes my BTC call for Friday 18 Dec 2026 to entry.txt.

The thinking is simple. Price flushed from $50,433 to under $45,000,
Fear and Greed dropped to 5, and shorts got crowded. Covering into
Friday expiry on thin holiday liquidity should push it back up, but
the $48k to $50k area is full of trapped dip buyers, so that is where
I expect it to stall.
"""

import os

LINE = (
    "BTC $47,860 Friday Dec 18: crowded shorts after the "
    "$50,433-to-$45k flush (Fear & Greed 5) cover into thin "
    "pre-holiday liquidity at Friday's options expiry."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
