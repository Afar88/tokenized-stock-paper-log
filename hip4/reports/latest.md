# HIP-4 paper market-maker: latest run

Run 1297 at 2026-12-30 06:11 UTC. **Paper only**: no wallet, no real orders.

- **Status:** OK
- **Markets worked:** 1 of max 8
- **Quotes resting:** 2 (2 new, 0 kept from earlier runs)
- **Fills this run:** none
- **Inventory:** flat
- **Equity:** $21.76 vs $30.00 start ($-8.24); cash $21.76, inventory $0.00
- **PnL:** realized $-8.24 (after fees), unrealized $+0.00; fees paid $0.0153
- **Drawdown guard:** ok
- **Trading rules:** on; US regular session closed (before the open); next macro release FOMC minutes 2026-12-30 14:00 ET (crypto/index pause ±30/30 min); shock pauses: #93440 until 06:18 UTC (book spread 22.4c is 4.7x its recent median); #93951 until 06:38 UTC (book spread 9.7c is 2.7x its recent median)
- **Headlines:** 10 checked, 0 flagged, pauses active: none

## Markets

| Market | State | Fair (band) | Book | Quotes | Position | Cost basis | Buying reserved | Inventory skew | Trend A/B |
| :--- | :--- | ---: | :--- | :--- | :--- | ---: | ---: | ---: | :--- |
| #93364 BTC >= 47900 at 12-30 21:00 UTC (fox 60s VWAP) | quote | 83.6c (74.3c-90.6c) | 79.7c / 86.3c | bid 4 @ 75.4c (open), ask 37 @ 91.8c (open) | flat | $0.00 | $6.05 | 0 | B tilt +2.13c (perp +0.32%) |

- **#93364 model:** perp 48743.5, sigma 47.0% (realized 41.2%, book-implied 52.8%, realized weight 0.50), half-width 8.1c (width x1.00), fee x2; type crypto daily (fox VWAP); reference **proxy: HL BTC perp mid (Outfox index = 1s VWAP of these perp trades)**, recent-print VWAP gap n/a (0 prints), 60s averaging in the variance; competition score 2.633 (1 bot/two-sided makers); `perp:BTC|priceDescription:1s VWAP (size weighted; carry; 1d) https://outfox.trade/explorer/?perp=BTC|seconds:60|threshold:47900|time:20261230-2100`

## Competition filter (this run)

Not-held markets that passed the other filters, scored on public prints of the last 6h. Skip when the spread is under 2c or 2+ known-bot / two-sided-maker addresses traded.

| Market | Spread | Prints | Known bots | Two-sided makers | Score | Result |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| #93440 BTC >= 47000 at 12-30 21:00 UTC (out) | 23.7c | 8 | 0 | 0 | 15 | ok |
| #93364 BTC >= 47900 at 12-30 21:00 UTC (fox 60s VWAP) | 6.6c | 20 | 0 | 1 | 2.633 | ok |
| #93951 SOL >= 60.162 at 12-31 06:00 UTC (daily) | 3.6c | 12 | 0 | 1 | 1.015 | ok |
| #87795 xyz:NVDA >= 145 at 01-08 21:00 UTC (skew) | 8.8c | 0 | 0 | 0 | 0 | ok |
| #87794 xyz:NVDA >= 140 at 01-08 21:00 UTC (skew) | 9.0c | 0 | 0 | 0 | 0 | ok |
| #91885 xyz:SP500 >= 7420 at 01-04 21:00 UTC (skew) | 5.0c | 0 | 0 | 0 | 0 | ok |
| #87802 xyz:DRAM >= 38 at 01-08 21:00 UTC (skew) | 4.7c | 0 | 0 | 0 | 0 | ok |
| #93385 HYPE >= 66 at 12-30 21:00 UTC (out) | 8.4c | 20 | 1 | 2 | 1.402 | competition: 2+ known-bot/two-sided makers |
| #93944 BTC >= 48663 at 12-31 06:00 UTC (daily) | 1.1c | 20 | 0 | 0 | 1.093 | competition: spread under 2c |
| #93442 BTC >= 48000 at 12-30 21:00 UTC (out) | 1.2c | 20 | 1 | 1 | 0.221 | competition: spread under 2c |

## Why markets were skipped (this run)

| Reason | Markets |
| :--- | ---: |
| type sports | 196 |
| 24h volume < $200 | 115 |
| type other | 45 |
| type touch | 29 |
| type range/scalar | 29 |
| same-day stock/index/commodity strike | 28 |
| under 6h to expiry | 15 |
| empty/one-sided book | 8 |
| spread over 30c | 2 |
| competition: spread under 2c | 2 |
| competition: 2+ known-bot/two-sided makers | 1 |
| shock breaker: pause | 2 |
| US hours: before the open | 4 |

## Self-grading

- **Fills graded:** 13 of 15 fills (111 shares) have at least one timed markout; timed horizons ok 38, pending 6, missing 1. Markout = PnL per share vs our fill price, from our side, against the later book mid (share-weighted).

| Market type | Side | +10m | +30m | +60m | At settlement |
| :--- | :--- | ---: | ---: | ---: | ---: |
| crypto daily | bid (bought YES) | +0.97c (n=1) | -5.06c (n=1) | -9.66c (n=1) | -31.20c (n=1) |
| stock/index binary | ask (sold YES / bought NO) | +0.74c (n=4) | -2.96c (n=4) | -3.37c (n=4) | +43.23c (n=4) |
| stock/index binary | bid (bought YES) | -3.44c (n=7) | -7.29c (n=8) | -7.74c (n=8) | -34.12c (n=8) |
| **all** |  | -1.07c (n=12) | -5.61c (n=13) | -6.43c (n=13) | -7.59c (n=13) |

- **Calibration:** 15 settled markets scored (model fair and book mid from our last snapshot before expiry); 14 priced markets not settled/scored yet. Lower is better.

| Market type | Settled | Model Brier | Book Brier | Model log loss | Book log loss | Avg hours before expiry |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| crypto binary | 2 | 0.1744 | 0.0550 | 0.5109 | 0.2613 | 12.4 |
| crypto daily | 5 | 0.1582 | 0.1569 | 0.4718 | 0.4732 | 6.9 |
| crypto daily (fox VWAP) | 6 | 0.1069 | 0.1323 | 0.3669 | 0.4244 | 1.3 |
| stock/index binary | 2 | 0.1623 | 0.1512 | 0.4926 | 0.4634 | 6.5 |
| **all** | 15 | 0.1404 | 0.1327 | 0.4378 | 0.4241 | |

- **Trend-tilt A/B test:** on. Group B moves S by 0.5 x the perp's last 30-min return (fair change capped at 3c); group A gets no tilt. Groups are fixed per market by a hash of the outcome id; fills and markets from before the test are not counted.

| Group | Fills (shares) | Avg +30m markout | Settled markets | Model Brier | Book Brier |
| :--- | ---: | ---: | ---: | ---: | ---: |
| A control | 0 (0) | n/a (n=0) | 1 | 0.7446 | 0.7286 |
| B trend tilt | 2 (2) | n/a (n=0) | 2 | 0.0012 | 0.0078 |

- **Auto-tuning:** on, gated. Width needs 30 graded fills per type (range 0.8-2, <= 0.1/day); vol blend needs 20 settlements per type (range 0.3-0.7, <= 0.05/day).

| Market type | Width x | Realized-vol weight | Graded fills (gate) | Avg +30m markout | Settlements (gate) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| crypto daily | 1.00 | 0.50 | 1/30 | -5.06c | 4/20 |
| crypto binary | 1.00 | 0.50 | 0/30 | n/a | 1/20 |
| stock/index binary | 1.00 | 0.50 | 12/30 | -5.67c | 2/20 |
| crypto daily (fox VWAP) | 1.00 | 0.50 | 0/30 | n/a | 6/20 |

Tuning changes: none yet.

Today's runs: [2026-12-30.md](2026-12-30.md).
