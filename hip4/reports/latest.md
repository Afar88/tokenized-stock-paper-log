# HIP-4 paper market-maker: latest run

Run 635 at 2026-12-29 20:45 UTC. **Paper only**: no wallet, no real orders.

- **Status:** OK
- **Markets worked:** 2 of max 3
- **Quotes resting:** 1 (0 new, 1 kept from earlier runs)
- **Fills this run:** none
- **Inventory:** #91995 25 YES @ 12.1c; #92468 10 YES @ 31.2c
- **Equity:** $25.24 vs $30.00 start ($-4.76); cash $21.71, inventory $3.54
- **PnL:** realized $-2.15 (after fees), unrealized $-2.61; fees paid $0.0151
- **Drawdown guard:** ok
- **Trading rules:** on; US regular session open; next macro release FOMC minutes 2026-12-30 14:00 ET (crypto/index pause ±30/30 min); shock pauses: #92468 until 21:11 UTC (book spread 3.5c is 2.4x its recent median)
- **Exit guard:** #92468 exit guard: held ask at 23.4c (wanted 12.7c; shock breaker pause, headline pause)
- **Notes:** #91995 empty/one-sided book; marked at cost; #92468 headline tripwire: opening quotes paused until 2026-12-29 21:30 UTC; `U.S. Judge Blocks CFTC Approval Of Stock Perpetuals, Suspending Contracts At Coinbase, Kalshi - Bitcoin Magazine — Regulatory setbacks for crypto exchanges like Coinbase introduce uncertainty and potential negative sentiment for the broader crypto market, including Bitcoin.`; #91995 past the quote cutoff; holding to settlement; #92468 shock breaker until 21:11 UTC (book spread 3.5c is 2.4x its recent median): closing quotes only; #87795 headline tripwire: opening quotes paused until 2026-12-29 21:30 UTC; `Cuba Strikes And China Chip Curbs Rattle Wall Street In Final Trading Days Of 2026: DJIA and Nvidia in Focus - Foreign Policy Journal — New China chip curbs rattle markets and directly impact Nvidia's business prospects.`; #92468 exit guard: held ask at 23.4c (wanted 12.7c; shock breaker pause, headline pause)

## Markets

| Market | State | Fair (band) | Book | Quotes | Position | Cost basis | Buying reserved |
| :--- | :--- | ---: | :--- | :--- | :--- | ---: | ---: |
| #91995 xyz:GOLD >= 3597.1 at 12-29 22:00 UTC (out) | hold to settlement | n/a | n/a | none | 25 YES @ 12.1c | $3.02 | $0.00 |
| #92468 BTC >= 49030 at 12-30 06:00 UTC (daily) | reduce | 6.1c (2.0c-15.0c) | 3.5c / 6.7c | ask 10 @ 23.4c (reduce, kept) | 10 YES @ 31.2c | $3.12 | $0.00 |

- **#92468 model:** perp 47960.5, sigma 44.1% (realized 46.5%, book-implied 41.7%, realized weight 0.50), half-width 6.5c (width x1.00), fee x1; type crypto daily; `class:priceBinary|underlying:BTC|expiry:20261230-0600|targetPrice:49030|period:1d`

## Competition filter (this run)

Not-held markets that passed the other filters, scored on public prints of the last 6h. Skip when the spread is under 2c or 2+ known-bot / two-sided-maker addresses traded.

| Market | Spread | Prints | Known bots | Two-sided makers | Score | Result |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| #87795 xyz:NVDA >= 145 at 01-08 21:00 UTC (skew) | 6.3c | 0 | 0 | 0 | 0 | ok |

## Why markets were skipped (this run)

| Reason | Markets |
| :--- | ---: |
| type sports | 215 |
| 24h volume < $500 | 67 |
| under 6h to expiry | 58 |
| type other | 49 |
| under 1h to expiry | 32 |
| type touch | 29 |
| type range/scalar | 29 |
| expired | 9 |
| headline tripwire | 2 |
| empty/one-sided book | 1 |

## Self-grading

- **Fills graded:** 13 of 13 fills (109 shares) have at least one timed markout; timed horizons ok 38, pending 0, missing 1. Markout = PnL per share vs our fill price, from our side, against the later book mid (share-weighted).

| Market type | Side | +10m | +30m | +60m | At settlement |
| :--- | :--- | ---: | ---: | ---: | ---: |
| crypto daily | bid (bought YES) | +0.97c (n=1) | -5.06c (n=1) | -9.66c (n=1) | n/a |
| stock/index binary | ask (sold YES / bought NO) | +0.74c (n=4) | -2.96c (n=4) | -3.37c (n=4) | n/a |
| stock/index binary | bid (bought YES) | -3.44c (n=7) | -7.29c (n=8) | -7.74c (n=8) | n/a |
| **all** |  | -1.07c (n=12) | -5.61c (n=13) | -6.43c (n=13) | n/a |

- **Calibration:** 1 settled markets scored (model fair and book mid from our last snapshot before expiry); 14 priced markets not settled/scored yet. Lower is better.

| Market type | Settled | Model Brier | Book Brier | Model log loss | Book log loss | Avg hours before expiry |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| crypto daily | 1 | 0.0204 | 0.0179 | 0.1541 | 0.1437 | 6.1 |
| **all** | 1 | 0.0204 | 0.0179 | 0.1541 | 0.1437 | |

- **Auto-tuning:** on, gated. Width needs 30 graded fills per type (range 0.8-2, <= 0.1/day); vol blend needs 20 settlements per type (range 0.3-0.7, <= 0.05/day).

| Market type | Width x | Realized-vol weight | Graded fills (gate) | Avg +30m markout | Settlements (gate) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| crypto daily | 1.00 | 0.50 | 1/30 | -5.06c | 1/20 |
| crypto binary | 1.00 | 0.50 | 0/30 | n/a | 0/20 |
| stock/index binary | 1.00 | 0.50 | 12/30 | -5.67c | 0/20 |
| crypto daily (fox VWAP) | 1.00 | 0.50 | 0/30 | n/a | 0/20 |

Tuning changes: none yet.

Today's runs: [2026-12-29.md](2026-12-29.md).
