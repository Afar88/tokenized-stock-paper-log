# HIP-4 paper market-maker: latest run

Run 2514 at 2026-12-31 14:12 UTC. **Paper only**: no wallet, no real orders.

- **Status:** PAUSED
- **Markets worked:** 0 of max 8
- **Quotes resting:** 0 (0 new, 0 kept from earlier runs)
- **Fills this run:** none
- **Inventory:** flat
- **Equity:** $15.51 vs $30.00 start ($-14.49); cash $15.51, inventory $0.00
- **PnL:** realized $-14.49 (after fees), unrealized $+0.00; fees paid $0.0153
- **Drawdown guard:** paused
- **Trading rules:** on; US regular session closed (before the open); next macro release NFP 2027-01-08 08:30 ET (crypto/index pause ±30/30 min); shock pauses: none
- **Headlines:** 0 checked, 0 flagged, pauses active: none
- **Notes:** drawdown pause until 2026-12-31 14:54 UTC

## Why markets were skipped (this run)

| Reason | Markets |
| :--- | ---: |
| type sports | 178 |
| 24h volume < $200 | 104 |
| type other | 41 |
| type range/scalar | 29 |
| type touch | 27 |
| under 6h to expiry | 11 |
| under 1h to expiry | 5 |
| crypto underlying not in list | 4 |

## Self-grading

- **Fills graded:** 17 of 17 fills (125 shares) have at least one timed markout; timed horizons ok 48, pending 0, missing 3. Markout = PnL per share vs our fill price, from our side, against the later book mid (share-weighted).

| Market type | Side | +10m | +30m | +60m | At settlement |
| :--- | :--- | ---: | ---: | ---: | ---: |
| crypto daily | ask (sold YES / bought NO) | -3.25c (n=2) | -3.44c (n=3) | -3.24c (n=3) | -44.61c (n=3) |
| crypto daily | bid (bought YES) | +0.97c (n=1) | -5.05c (n=2) | -9.19c (n=2) | -23.84c (n=2) |
| stock/index binary | ask (sold YES / bought NO) | +0.74c (n=4) | -2.96c (n=4) | -3.37c (n=4) | +43.23c (n=4) |
| stock/index binary | bid (bought YES) | -3.44c (n=7) | -7.29c (n=8) | -7.74c (n=8) | -34.12c (n=8) |
| **all** |  | -1.38c (n=14) | -5.35c (n=17) | -6.04c (n=17) | -11.58c (n=17) |

- **Calibration:** 38 settled markets scored (model fair and book mid from our last snapshot before expiry); 2 priced markets not settled/scored yet. Lower is better.

| Market type | Settled | Model Brier | Book Brier | Model log loss | Book log loss | Avg hours before expiry |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| crypto binary | 12 | 0.1039 | 0.0864 | 0.3461 | 0.3266 | 11.0 |
| crypto daily | 7 | 0.1527 | 0.1451 | 0.4701 | 0.4564 | 9.3 |
| crypto daily (fox VWAP) | 17 | 0.0941 | 0.1028 | 0.3222 | 0.3493 | 5.7 |
| stock/index binary | 2 | 0.1623 | 0.1512 | 0.4926 | 0.4634 | 6.5 |
| **all** | 38 | 0.1116 | 0.1080 | 0.3660 | 0.3679 | |

- **Trend-tilt A/B test:** on. Group B moves S by 0.5 x the perp's last 30-min return (fair change capped at 3c); group A gets no tilt. Groups are fixed per market by a hash of the outcome id; fills and markets from before the test are not counted.

| Group | Fills (shares) | Avg +30m markout | Settled markets | Model Brier | Book Brier |
| :--- | ---: | ---: | ---: | ---: | ---: |
| A control | 0 (0) | n/a (n=0) | 11 | 0.1825 | 0.1742 |
| B trend tilt | 4 (16) | -3.54c (n=4) | 15 | 0.0583 | 0.0627 |

- **Auto-tuning:** on, gated. Width needs 30 graded fills per type (range 0.8-2, <= 0.1/day); vol blend needs 20 settlements per type (range 0.3-0.7, <= 0.05/day).

| Market type | Width x | Realized-vol weight | Graded fills (gate) | Avg +30m markout | Settlements (gate) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| crypto daily | 1.00 | 0.50 | 5/30 | -4.12c | 6/20 |
| crypto binary | 1.00 | 0.50 | 0/30 | n/a | 10/20 |
| stock/index binary | 1.00 | 0.50 | 12/30 | -5.67c | 2/20 |
| crypto daily (fox VWAP) | 1.00 | 0.50 | 0/30 | n/a | 17/20 |

Tuning changes: none yet.

Today's runs: [2026-12-31.md](2026-12-31.md).
