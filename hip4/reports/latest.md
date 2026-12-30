# HIP-4 paper market-maker: latest run

Run 2238 at 2026-12-30 15:12 UTC. **Paper only**: no wallet, no real orders.

- **Status:** PAUSED
- **Markets worked:** 0 of max 8
- **Quotes resting:** 0 (0 new, 0 kept from earlier runs)
- **Fills this run:** none
- **Inventory:** #93944 7 NO @ 45.0c; #93951 7 NO @ 44.3c
- **Equity:** $20.44 vs $30.00 start ($-9.56); cash $15.51, inventory $4.93
- **PnL:** realized $-8.24 (after fees), unrealized $-1.33; fees paid $0.0153
- **Drawdown guard:** paused
- **Trading rules:** on; US regular session open; next macro release FOMC minutes 2026-12-30 14:00 ET (crypto/index pause ±30/30 min); shock pauses: #93951 until 15:16 UTC (book spread 18.9c is 2.7x its recent median); #93380 until 15:13 UTC (book spread 5.9c is 2.0x its recent median)
- **Headlines:** 0 checked, 0 flagged, pauses active: ETH until 15:52 UTC, SOL until 15:47 UTC
- **Notes:** drawdown pause until 2026-12-31 14:54 UTC

## Why markets were skipped (this run)

| Reason | Markets |
| :--- | ---: |
| type sports | 190 |
| 24h volume < $200 | 83 |
| under 6h to expiry | 73 |
| type other | 45 |
| type range/scalar | 29 |
| type touch | 28 |
| under 1h to expiry | 5 |
| type external-feed | 3 |

## Self-grading

- **Fills graded:** 17 of 17 fills (125 shares) have at least one timed markout; timed horizons ok 46, pending 2, missing 3. Markout = PnL per share vs our fill price, from our side, against the later book mid (share-weighted).

| Market type | Side | +10m | +30m | +60m | At settlement |
| :--- | :--- | ---: | ---: | ---: | ---: |
| crypto daily | ask (sold YES / bought NO) | -3.25c (n=2) | +5.58c (n=2) | -0.52c (n=2) | n/a |
| crypto daily | bid (bought YES) | +0.97c (n=1) | -5.05c (n=2) | -9.19c (n=2) | -31.20c (n=1) |
| stock/index binary | ask (sold YES / bought NO) | +0.74c (n=4) | -2.96c (n=4) | -3.37c (n=4) | +43.23c (n=4) |
| stock/index binary | bid (bought YES) | -3.44c (n=7) | -7.29c (n=8) | -7.74c (n=8) | -34.12c (n=8) |
| **all** |  | -1.38c (n=14) | -4.85c (n=16) | -6.02c (n=16) | -7.59c (n=13) |

- **Calibration:** 16 settled markets scored (model fair and book mid from our last snapshot before expiry); 24 priced markets not settled/scored yet. Lower is better.

| Market type | Settled | Model Brier | Book Brier | Model log loss | Book log loss | Avg hours before expiry |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| crypto binary | 3 | 0.1197 | 0.0419 | 0.3762 | 0.2189 | 11.2 |
| crypto daily | 5 | 0.1582 | 0.1569 | 0.4718 | 0.4732 | 6.9 |
| crypto daily (fox VWAP) | 6 | 0.1069 | 0.1323 | 0.3669 | 0.4244 | 1.3 |
| stock/index binary | 2 | 0.1623 | 0.1512 | 0.4926 | 0.4634 | 6.5 |
| **all** | 16 | 0.1323 | 0.1254 | 0.4171 | 0.4060 | |

- **Trend-tilt A/B test:** on. Group B moves S by 0.5 x the perp's last 30-min return (fair change capped at 3c); group A gets no tilt. Groups are fixed per market by a hash of the outcome id; fills and markets from before the test are not counted.

| Group | Fills (shares) | Avg +30m markout | Settled markets | Model Brier | Book Brier |
| :--- | ---: | ---: | ---: | ---: | ---: |
| A control | 0 (0) | n/a (n=0) | 1 | 0.7446 | 0.7286 |
| B trend tilt | 4 (16) | +4.41c (n=3) | 3 | 0.0042 | 0.0105 |

- **Auto-tuning:** on, gated. Width needs 30 graded fills per type (range 0.8-2, <= 0.1/day); vol blend needs 20 settlements per type (range 0.3-0.7, <= 0.05/day).

| Market type | Width x | Realized-vol weight | Graded fills (gate) | Avg +30m markout | Settlements (gate) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| crypto daily | 1.00 | 0.50 | 4/30 | -0.57c | 4/20 |
| crypto binary | 1.00 | 0.50 | 0/30 | n/a | 2/20 |
| stock/index binary | 1.00 | 0.50 | 12/30 | -5.67c | 2/20 |
| crypto daily (fox VWAP) | 1.00 | 0.50 | 0/30 | n/a | 6/20 |

Tuning changes: none yet.

Today's runs: [2026-12-30.md](2026-12-30.md).
