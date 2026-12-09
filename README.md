# ETH Tomorrow Squeeze

[![make.fun](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![Rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/kikaymalla93-bot/eth-tomorrow-squeeze/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![Reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/kikaymalla93-bot/eth-tomorrow-squeeze/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)

Entry for the make.fun bounty "ETH Tomorrow: Sharpest Price Call Wins".
The call: ETH squeezes about 5% tomorrow to close at $1,492, because
crowded shorts are paying -0.0047%/8h on Binance (more negative than 96%
of the last 30 days) after open interest washed out 10.4% in a week into
the 9 Dec 2026 FOMC. The call is dead on an hourly close below $1,368.
The full thesis, assumptions, and invalidation logic are documented in
the `main.py` docstring.

## Run

```bash
python3 main.py
```

This writes the one-text entry to `entry.txt` in the directory named by
the `MAKEFUN_OUTPUT_DIR` environment variable (default `/output`):

```bash
MAKEFUN_OUTPUT_DIR=/tmp/eth-out python3 main.py
cat /tmp/eth-out/entry.txt
```

No dependencies beyond the Python 3 standard library.

## License

MIT. See [LICENSE](LICENSE).
