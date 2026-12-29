# HIP-4 paper market-maker: latest run

Run 727 at 2026-12-29 21:15 UTC. **Paper only**: no wallet, no real orders.

- **Status:** OK
- **Markets worked:** 3 of max 3
- **Quotes resting:** 3 (1 new, 2 kept from earlier runs)
- **Fills this run:** none
- **Inventory:** #91995 25 YES @ 12.1c; #92468 10 YES @ 31.2c
- **Equity:** $25.52 vs $30.00 start ($-4.48); cash $21.71, inventory $3.81
- **PnL:** realized $-2.15 (after fees), unrealized $-2.33; fees paid $0.0151
- **Drawdown guard:** ok
- **Trading rules:** on; US regular session closed (after the close); next macro release FOMC minutes 2026-12-30 14:00 ET (crypto/index pause ±30/30 min); shock pauses: none
- **Exit guard:** #92468 exit guard: held ask at 23.4c (wanted 14.5c; headline pause)
- **Notes:** #91995 empty/one-sided book; marked at cost; #92468 headline tripwire: opening quotes paused until 2026-12-29 22:05 UTC; `Top Cryptocurrencies Fall; Bitcoin Drops Below $48,000 Level - marketscreener.com — Bitcoin dropping below a significant psychological threshold like $48,000 indicates strong bearish momentum and potential liquidation risks in the short term.`; #91995 past the quote cutoff; holding to settlement; #92468 exit guard: held ask at 23.4c (wanted 14.5c; headline pause)

## Markets

| Market | State | Fair (band) | Book | Quotes | Position | Cost basis | Buying reserved |
| :--- | :--- | ---: | :--- | :--- | :--- | ---: | ---: |
| #91995 xyz:GOLD >= 3597.1 at 12-29 22:00 UTC (out) | hold to settlement | n/a | n/a | none | 25 YES @ 12.1c | $3.02 | $0.00 |
| #92468 BTC >= 49030 at 12-30 06:00 UTC (daily) | reduce | 7.5c (2.8c-16.7c) | 7.4c / 8.3c | ask 10 @ 23.4c (reduce, kept) | 10 YES @ 31.2c | $3.12 | $0.00 |
| #92472 SOL >= 60.127 at 12-30 06:00 UTC (daily) | quote | 14.4c (7.9c-23.7c) | 10.4c / 18.6c | ask 4 @ 21.9c (open, kept), bid 47 @ 6.4c (open) | flat | $0.00 | $6.13 |

- **#92468 model:** perp 48043.5, sigma 44.9% (realized 44.0%, book-implied 45.7%, realized weight 0.50), half-width 7.0c (width x1.00), fee x1; type crypto daily; `class:priceBinary|underlying:BTC|expiry:20261230-0600|targetPrice:49030|period:1d`
- **#92472 model:** perp 59.1685, sigma 48.1% (realized 47.9%, book-implied 48.4%, realized weight 0.50), half-width 7.9c (width x1.00), fee x1; type crypto daily; competition score 8.226 (0 bot/two-sided makers); `class:priceBinary|underlying:SOL|expiry:20261230-0600|targetPrice:60.127|period:1d`

## Competition filter (this run)

Not-held markets that passed the other filters, scored on public prints of the last 6h. Skip when the spread is under 2c or 2+ known-bot / two-sided-maker addresses traded.

| Market | Spread | Prints | Known bots | Two-sided makers | Score | Result |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| #92475 HYPE >= 68.715 at 12-30 06:00 UTC (daily) | 15.0c | 20 | 0 | 0 | 9.993 | ok |
| #92472 SOL >= 60.127 at 12-30 06:00 UTC (daily) | 8.2c | 12 | 0 | 0 | 8.226 | ok |
| #87795 xyz:NVDA >= 145 at 01-08 21:00 UTC (skew) | 6.0c | 0 | 0 | 0 | 0 | ok |
| #93442 BTC >= 48000 at 12-30 21:00 UTC (out) | 0.0c | 20 | 1 | 1 | 0 | competition: spread under 2c |

## Why markets were skipped (this run)

| Reason | Markets |
| :--- | ---: |
| type sports | 215 |
| 24h volume < $500 | 138 |
| type other | 49 |
| type touch | 29 |
| type range/scalar | 29 |
| under 6h to expiry | 19 |
| same-day stock/index/commodity strike | 9 |
| under 1h to expiry | 5 |
| headline tripwire | 1 |
| empty/one-sided book | 2 |
| competition: spread under 2c | 1 |

## Self-grading

- **Fills graded:** 13 of 13 fills (109 shares) have at least one timed markout; timed horizons ok 38, pending 0, missing 1. Markout = PnL per share vs our fill price, from our side, against the later book mid (share-weighted).

| Market type | Side | +10m | +30m | +60m | At settlement |
| :--- | :--- | ---: | ---: | ---: | ---: |
| crypto daily | bid (bought YES) | +0.97c (n=1) | -5.06c (n=1) | -9.66c (n=1) | n/a |
| stock/index binary | ask (sold YES / bought NO) | +0.74c (n=4) | -2.96c (n=4) | -3.37c (n=4) | +43.23c (n=4) |
| stock/index binary | bid (bought YES) | -3.44c (n=7) | -7.29c (n=8) | -7.74c (n=8) | -49.00c (n=7) |
| **all** |  | -1.07c (n=12) | -5.61c (n=13) | -6.43c (n=13) | -2.88c (n=11) |

- **Calibration:** 10 settled markets scored (model fair and book mid from our last snapshot before expiry); 6 priced markets not settled/scored yet. Lower is better.

| Market type | Settled | Model Brier | Book Brier | Model log loss | Book log loss | Avg hours before expiry |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| crypto binary | 2 | 0.1744 | 0.0550 | 0.5109 | 0.2613 | 12.4 |
| crypto daily | 1 | 0.0204 | 0.0179 | 0.1541 | 0.1437 | 6.1 |
| crypto daily (fox VWAP) | 6 | 0.1069 | 0.1323 | 0.3669 | 0.4244 | 1.3 |
| stock/index binary | 1 | 0.2848 | 0.2736 | 0.7629 | 0.7403 | 6.3 |
| **all** | 10 | 0.1296 | 0.1195 | 0.4140 | 0.3953 | |

- **Auto-tuning:** on, gated. Width needs 30 graded fills per type (range 0.8-2, <= 0.1/day); vol blend needs 20 settlements per type (range 0.3-0.7, <= 0.05/day).

| Market type | Width x | Realized-vol weight | Graded fills (gate) | Avg +30m markout | Settlements (gate) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| crypto daily | 1.00 | 0.50 | 1/30 | -5.06c | 1/20 |
| crypto binary | 1.00 | 0.50 | 0/30 | n/a | 1/20 |
| stock/index binary | 1.00 | 0.50 | 12/30 | -5.67c | 1/20 |
| crypto daily (fox VWAP) | 1.00 | 0.50 | 0/30 | n/a | 6/20 |

Tuning changes: none yet.

Today's runs: [2026-12-29.md](2026-12-29.md).
