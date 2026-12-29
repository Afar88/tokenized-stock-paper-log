# HIP-4 paper market-maker: latest run

Run 360 at 2026-12-29 19:15 UTC. **Paper only**: no wallet, no real orders.

- **Status:** OK
- **Markets worked:** 2 of max 3
- **Quotes resting:** 2 (0 new, 2 kept from earlier runs)
- **Fills this run:** none
- **Inventory:** #91995 25 YES @ 12.1c; #92468 10 YES @ 31.2c
- **Equity:** $25.56 vs $30.00 start ($-4.44); cash $21.71, inventory $3.85
- **PnL:** realized $-2.15 (after fees), unrealized $-2.29; fees paid $0.0151
- **Drawdown guard:** ok
- **Trading rules:** on; US regular session open; next macro release FOMC minutes 2026-12-30 14:00 ET (crypto/index pause ±30/30 min); shock pauses: #91903 until 19:45 UTC (HYPE perp moved 1.05% in 10 min (> 1%)); #92475 until 19:35 UTC (HYPE perp moved 1.13% in 10 min (> 1%)); #91900 until 19:35 UTC (HYPE perp moved 1.13% in 10 min (> 1%)); #91894 until 19:45 UTC (HYPE perp moved 1.05% in 10 min (> 1%))
- **Exit guard:** #91995 exit guard: held ask at 2.0c (wanted 1.6c; headline pause); #92468 exit guard: held ask at 23.4c (wanted 16.9c; headline pause)
- **Notes:** #91995 empty/one-sided book; marked at cost; #91995 headline tripwire: opening quotes paused until 2026-12-29 20:10 UTC; `Gold price sinks below $3,600 as US Dollar hits fresh 2026 high - www.tmgm.com — Gold prices are reported sinking below $3,600 due to a strong US Dollar.`; #92468 headline tripwire: opening quotes paused until 2026-12-29 20:15 UTC; `Bitcoin falls below $48,000 amid rising Treasury yields and declining risk appetite - Economies.com — Bitcoin dropping below a key psychological threshold of $48,000 due to broader macroeconomic pressures is likely to trigger further near-term selling.`; #91995 empty/one-sided book: no opening quotes or top-ups, reduce only; we leave it once flat; #91911 headline tripwire: opening quotes paused until 2026-12-29 19:25 UTC; `Report: Bitmine Pauses ETH Purchases After 76-Week Buying Streak - WEEX — Bitmine pausing its prolonged ETH buying streak removes a consistent source of demand, which could negatively impact the asset's price in the short term.`; #87795 headline tripwire: opening quotes paused until 2026-12-29 20:05 UTC; `Amazon to raise rental price for Nvidia B200 AI chips by 10% to $15.63 per hour - Crypto Briefing — Amazon raising rental prices for Nvidia AI chips indicates strong demand and favorable pricing power for Nvidia's hardware.`; #91898 headline tripwire: opening quotes paused until 2026-12-29 20:15 UTC; `Bitcoin falls below $48,000 amid rising Treasury yields and declining risk appetite - Economies.com — Bitcoin dropping below a key psychological threshold of $48,000 due to broader macroeconomic pressures is likely to trigger further near-term selling.`; #91995 exit guard: held ask at 2.0c (wanted 1.6c; headline pause); #92468 exit guard: held ask at 23.4c (wanted 16.9c; headline pause)

## Markets

| Market | State | Fair (band) | Book | Quotes | Position | Cost basis | Buying reserved |
| :--- | :--- | ---: | :--- | :--- | :--- | ---: | ---: |
| #91995 xyz:GOLD >= 3597.1 at 12-29 22:00 UTC (out) | reduce only (bad book) | 0.0c (0.0c-0.6c) | n/a / 4.0c | ask 25 @ 2.0c (reduce, kept) | 25 YES @ 12.1c | $3.02 | $0.00 |
| #92468 BTC >= 49030 at 12-30 06:00 UTC (daily) | reduce | 9.5c (4.1c-18.9c) | 7.2c / 9.4c | ask 10 @ 23.4c (reduce, kept) | 10 YES @ 31.2c | $3.12 | $0.00 |

- **#91995 model:** perp 3546.85, sigma 21.3% (realized 16.4%, book-implied n/a, realized weight 0.50), half-width 1.5c (width x1.00), fee x2; type stock/index binary; `perp:xyz:GOLD|priceDescription:xyz:GOLD-USDC perp mark|seconds:60|threshold:3597.1|time:20261229-2200`
- **#92468 model:** perp 47923.5, sigma 50.0% (realized 52.7%, book-implied 47.3%, realized weight 0.50), half-width 7.4c (width x1.00), fee x1; type crypto daily; `class:priceBinary|underlying:BTC|expiry:20261230-0600|targetPrice:49030|period:1d`

## Competition filter (this run)

Not-held markets that passed the other filters, scored on public prints of the last 6h. Skip when the spread is under 2c or 2+ known-bot / two-sided-maker addresses traded.

| Market | Spread | Prints | Known bots | Two-sided makers | Score | Result |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| #92475 HYPE >= 68.715 at 12-30 06:00 UTC (daily) | 23.5c | 20 | 0 | 0 | 10 | ok |
| #91911 ETH >= 1520 at 12-29 21:00 UTC (fox 60s VWAP) | 7.3c | 20 | 0 | 0 | 7.272 | ok |
| #91900 HYPE >= 64 at 12-29 21:00 UTC (fox 60s VWAP) | 15.0c | 20 | 0 | 1 | 4.285 | ok |
| #91903 HYPE >= 63 at 12-29 21:00 UTC (fox 60s VWAP) | 18.4c | 20 | 0 | 1 | 4 | ok |
| #87795 xyz:NVDA >= 145 at 01-08 21:00 UTC (skew) | 8.3c | 2 | 0 | 0 | 2.75 | ok |
| #91894 HYPE >= 65 at 12-29 21:00 UTC (fox 60s VWAP) | 8.3c | 20 | 0 | 1 | 2.365 | ok |
| #91898 BTC >= 48000 at 12-29 21:00 UTC (fox 60s VWAP) | 2.7c | 20 | 0 | 1 | 0.733 | ok |

## Why markets were skipped (this run)

| Reason | Markets |
| :--- | ---: |
| type sports | 215 |
| 24h volume < $500 | 84 |
| under 6h to expiry | 58 |
| type other | 49 |
| type touch | 29 |
| type range/scalar | 29 |
| empty/one-sided book | 10 |
| headline tripwire | 5 |
| held market: empty/one-sided book (reduce only) | 1 |
| shock breaker: pause | 2 |
| shock breaker: tripped | 2 |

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
