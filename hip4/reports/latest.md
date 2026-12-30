# HIP-4 paper market-maker: latest run

Run 1137 at 2026-12-30 03:13 UTC. **Paper only**: no wallet, no real orders.

- **Status:** OK
- **Markets worked:** 1 of max 8
- **Quotes resting:** 1 (0 new, 1 kept from earlier runs)
- **Fills this run:** none
- **Inventory:** #92468 10 YES @ 31.2c
- **Equity:** $21.89 vs $30.00 start ($-8.11); cash $21.71, inventory $0.18
- **PnL:** realized $-5.17 (after fees), unrealized $-2.94; fees paid $0.0151
- **Drawdown guard:** ok
- **Trading rules:** on; US regular session closed (after the close); next macro release FOMC minutes 2026-12-30 14:00 ET (crypto/index pause ±30/30 min); shock pauses: #92468 until 03:28 UTC (book spread 3.8c is 3.9x its recent median)
- **Exit guard:** #92468 exit guard: held ask at 27.1c (wanted 8.5c; shock breaker pause)
- **Headlines:** 2 checked, 0 flagged, pauses active: none
- **Notes:** #92468 shock breaker until 03:28 UTC (book spread 3.8c is 3.9x its recent median): closing quotes only; #92468 exit guard: held ask at 27.1c (wanted 8.5c; shock breaker pause)

## Markets

| Market | State | Fair (band) | Book | Quotes | Position | Cost basis | Buying reserved | Inventory skew | Trend A/B |
| :--- | :--- | ---: | :--- | :--- | :--- | ---: | ---: | ---: | :--- |
| #92468 BTC >= 49030 at 12-30 06:00 UTC (daily) | reduce | 4.9c (2.3c-12.6c) | 1.2c / 2.4c | ask 10 @ 27.1c (reduce, kept) | 10 YES @ 31.2c | $3.12 | $0.00 | -1.60c (holding YES) | B tilt +1.57c (perp +0.29%) |

- **#92468 model:** perp 48304.5, sigma 45.8% (realized 39.6%, book-implied 52.0%, realized weight 0.50), half-width 5.1c (width x1.00), fee x1; type crypto daily; `class:priceBinary|underlying:BTC|expiry:20261230-0600|targetPrice:49030|period:1d`

## Competition filter (this run)

Not-held markets that passed the other filters, scored on public prints of the last 6h. Skip when the spread is under 2c or 2+ known-bot / two-sided-maker addresses traded.

| Market | Spread | Prints | Known bots | Two-sided makers | Score | Result |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| #87795 xyz:NVDA >= 145 at 01-08 21:00 UTC (skew) | 8.9c | 0 | 0 | 0 | 0 | ok |
| #87794 xyz:NVDA >= 140 at 01-08 21:00 UTC (skew) | 8.5c | 0 | 0 | 0 | 0 | ok |
| #91885 xyz:SP500 >= 7420 at 01-04 21:00 UTC (skew) | 4.6c | 0 | 0 | 0 | 0 | ok |
| #87802 xyz:DRAM >= 38 at 01-08 21:00 UTC (skew) | 4.7c | 0 | 0 | 0 | 0 | ok |
| #93443 BTC >= 48500 at 12-30 21:00 UTC (out) | 3.5c | 20 | 0 | 2 | 0.779 | competition: 2+ known-bot/two-sided makers |
| #93385 HYPE >= 66 at 12-30 21:00 UTC (out) | 2.2c | 18 | 1 | 2 | 0.395 | competition: 2+ known-bot/two-sided makers |
| #93382 HYPE >= 64 at 12-30 21:00 UTC (out) | 1.6c | 20 | 0 | 1 | 0.305 | competition: spread under 2c |
| #93442 BTC >= 48000 at 12-30 21:00 UTC (out) | 1.7c | 20 | 0 | 2 | 0.226 | competition: spread under 2c |
| #93444 BTC >= 49000 at 12-30 21:00 UTC (out) | 1.3c | 20 | 1 | 2 | 0.22 | competition: spread under 2c |
| #93384 HYPE >= 65 at 12-30 21:00 UTC (out) | 1.8c | 20 | 1 | 3 | 0.163 | competition: spread under 2c |

## Why markets were skipped (this run)

| Reason | Markets |
| :--- | ---: |
| type sports | 202 |
| 24h volume < $200 | 118 |
| type other | 45 |
| type touch | 29 |
| type range/scalar | 29 |
| same-day stock/index/commodity strike | 26 |
| under 6h to expiry | 18 |
| crypto market not daily | 6 |
| empty/one-sided book | 5 |
| competition: spread under 2c | 4 |
| competition: 2+ known-bot/two-sided makers | 2 |
| US hours: after the close | 4 |

## Self-grading

- **Fills graded:** 13 of 13 fills (109 shares) have at least one timed markout; timed horizons ok 38, pending 0, missing 1. Markout = PnL per share vs our fill price, from our side, against the later book mid (share-weighted).

| Market type | Side | +10m | +30m | +60m | At settlement |
| :--- | :--- | ---: | ---: | ---: | ---: |
| crypto daily | bid (bought YES) | +0.97c (n=1) | -5.06c (n=1) | -9.66c (n=1) | n/a |
| stock/index binary | ask (sold YES / bought NO) | +0.74c (n=4) | -2.96c (n=4) | -3.37c (n=4) | +43.23c (n=4) |
| stock/index binary | bid (bought YES) | -3.44c (n=7) | -7.29c (n=8) | -7.74c (n=8) | -34.12c (n=8) |
| **all** |  | -1.07c (n=12) | -5.61c (n=13) | -6.43c (n=13) | -5.21c (n=12) |

- **Calibration:** 11 settled markets scored (model fair and book mid from our last snapshot before expiry); 9 priced markets not settled/scored yet. Lower is better.

| Market type | Settled | Model Brier | Book Brier | Model log loss | Book log loss | Avg hours before expiry |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| crypto binary | 2 | 0.1744 | 0.0550 | 0.5109 | 0.2613 | 12.4 |
| crypto daily | 1 | 0.0204 | 0.0179 | 0.1541 | 0.1437 | 6.1 |
| crypto daily (fox VWAP) | 6 | 0.1069 | 0.1323 | 0.3669 | 0.4244 | 1.3 |
| stock/index binary | 2 | 0.1623 | 0.1512 | 0.4926 | 0.4634 | 6.5 |
| **all** | 11 | 0.1214 | 0.1113 | 0.3966 | 0.3763 | |

- **Trend-tilt A/B test:** on. Group B moves S by 0.5 x the perp's last 30-min return (fair change capped at 3c); group A gets no tilt. Groups are fixed per market by a hash of the outcome id; fills and markets from before the test are not counted.

| Group | Fills (shares) | Avg +30m markout | Settled markets | Model Brier | Book Brier |
| :--- | ---: | ---: | ---: | ---: | ---: |
| A control | 0 (0) | n/a (n=0) | 0 | n/a | n/a |
| B trend tilt | 0 (0) | n/a (n=0) | 0 | n/a | n/a |

- **Auto-tuning:** on, gated. Width needs 30 graded fills per type (range 0.8-2, <= 0.1/day); vol blend needs 20 settlements per type (range 0.3-0.7, <= 0.05/day).

| Market type | Width x | Realized-vol weight | Graded fills (gate) | Avg +30m markout | Settlements (gate) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| crypto daily | 1.00 | 0.50 | 1/30 | -5.06c | 1/20 |
| crypto binary | 1.00 | 0.50 | 0/30 | n/a | 1/20 |
| stock/index binary | 1.00 | 0.50 | 12/30 | -5.67c | 2/20 |
| crypto daily (fox VWAP) | 1.00 | 0.50 | 0/30 | n/a | 6/20 |

Tuning changes: none yet.

Today's runs: [2026-12-30.md](2026-12-30.md).
