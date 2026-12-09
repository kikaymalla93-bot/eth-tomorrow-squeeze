"""ETH Tomorrow: Sharpest Price Call Wins -- entry generator.

Thesis (9 Dec 2026, morning WIB):
ETH trades near $1,414 after falling about 10% in a week and 52% year to
date, so the marginal seller is late, not early. Binance perpetual funding
is -0.0047% per 8 hours: shorts are paying longs to hold a crowded bearish
position, and that print is more negative than 96% of the last 30 days.
Open interest has already washed out 10.4% in seven days, which means much
of the leveraged long base that could be force-sold has left. Into today's
FOMC, that positioning is asymmetric: a merely in-line decision forces
paying shorts to cover into thin post-washout liquidity, while a hawkish
surprise is the outcome the crowd has already paid to position for. The
call is therefore a squeeze, not a trend reversal: ETH rises about 5%
tomorrow to close at $1,492, the top of the options-implied +/-4.4% range
of $1,368-$1,492.

Assumptions:
1. Spot reference is about $1,414 on the morning of 9 Dec 2026 WIB and the
   FOMC decision lands today, so tomorrow's close is the first full session
   that can reprice crowded shorts after the event.
2. Funding stays negative into the decision; if funding flips positive
   before the FOMC, the crowded-short premise is gone.
3. The 10.4% open-interest washout reflects de-risking already done, not
   fresh short initiation. Fresh shorts would show rising open interest
   alongside negative funding, the opposite of what is observed.
4. Options pricing of $1,368-$1,492 frames the plausible one-day range;
   $1,492 is chosen as a close, not an intraday wick, so the call requires
   short covering to persist into the close.
5. Known counterweight: liquidation walls are heavier below ($12.2M of
   longs) than above ($1.3M of shorts), so a break lower can cascade
   faster than a break higher. That is exactly why invalidation is tight.

Invalidation:
The thesis is dead on an hourly close below $1,368, the bottom of the
options-implied range. An hourly close there confirms the hawkish or
risk-off path, exposes the $12.2M long liquidation wall below, and means
shorts were right rather than crowded. No averaging down and no moving
the level: below $1,368 on an hourly close, the squeeze call is wrong.
"""

import os
from pathlib import Path

ENTRY = (
    "Tomorrow ETH squeezes 5% to close $1,492: crowded shorts pay "
    "-0.0047%/8h on Binance, more negative than 96% of the last 30 days, "
    "after open "
    "interest washed out 10.4% in a week into today's FOMC. Dead on an "
    "hourly close below $1,368."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="ascii")


if __name__ == "__main__":
    main()
