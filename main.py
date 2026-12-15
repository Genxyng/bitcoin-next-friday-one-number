"""Bitcoin Next Friday: one number, one reason.

Writes a single line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
outside the grader): an exact BTC USD call for Friday 18 Dec 2026 and the
one concrete reason behind it.

The call, as of 15 Dec 2026: BTC has flushed from $50,433 (9 Dec) to below
$45,000, down about 5% on the day, with the Fear & Greed index at 5-6 and
the dollar index near 106. That is capitulation positioning, not a fresh
trend leg: shorts are crowded into extreme fear, and pre-holiday books are
thin, so covering into Friday's options expiry lifts price harder than
spot buying would. The number sits below the $48k-$50k zone where trapped
dip-buyers from the slide will sell, so the squeeze stalls there.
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
