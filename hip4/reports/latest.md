# HIP-4 paper market-maker: latest run

Run 4754 at 2027-01-02 07:13 UTC. **Paper only**: no wallet, no real orders.

- **Status:** PAUSED
- **Markets worked:** 0 of max 8
- **Quotes resting:** 0 (0 new, 0 kept from earlier runs)
- **Fills this run:** none
- **Inventory:** flat
- **Equity:** $15.85 vs $30.00 start ($-14.15); cash $15.85, inventory $0.00
- **PnL:** realized $-14.15 (after fees), unrealized $+0.00; fees paid $0.0234
- **Drawdown guard:** paused
- **Trading rules:** on; US regular session closed (weekend); next macro release NFP 2027-01-08 08:30 ET (crypto/index pause ±30/30 min); shock pauses: none
- **Headlines:** 0 checked, 0 flagged, pauses active: none
- **Notes:** drawdown pause until 2027-01-02 11:00 UTC

## Why markets were skipped (this run)

| Reason | Markets |
| :--- | ---: |
| type sports | 177 |
| 24h volume < $200 | 125 |
| type other | 40 |
| type touch | 29 |
| type range/scalar | 29 |
| under 6h to expiry | 14 |
| under 1h to expiry | 5 |
| type external-feed | 3 |

## Self-grading

- **Fills graded:** 22 of 22 fills (155 shares) have at least one timed markout; timed horizons ok 63, pending 0, missing 3. Markout = PnL per share vs our fill price, from our side, against the later book mid (share-weighted).

| Market type | Side | +10m | +30m | +60m | At settlement |
| :--- | :--- | ---: | ---: | ---: | ---: |
| crypto daily | ask (sold YES / bought NO) | -2.24c (n=3) | -4.46c (n=4) | -3.47c (n=4) | -8.18c (n=4) |
| crypto daily | bid (bought YES) | +0.97c (n=1) | -5.05c (n=2) | -9.19c (n=2) | -23.84c (n=2) |
| crypto daily (fox VWAP) | ask (sold YES / bought NO) | -8.69c (n=1) | -7.01c (n=1) | -10.33c (n=1) | -46.86c (n=1) |
| crypto daily (fox VWAP) | bid (bought YES) | -7.26c (n=3) | -9.56c (n=3) | -13.31c (n=3) | -10.32c (n=3) |
| stock/index binary | ask (sold YES / bought NO) | +0.74c (n=4) | -2.96c (n=4) | -3.37c (n=4) | +43.23c (n=4) |
| stock/index binary | bid (bought YES) | -3.44c (n=7) | -7.29c (n=8) | -7.74c (n=8) | -34.12c (n=8) |
| **all** |  | -2.40c (n=19) | -5.90c (n=22) | -6.84c (n=22) | -9.11c (n=22) |

- **Calibration:** 75 settled markets scored (model fair and book mid from our last snapshot before expiry); 11 priced markets not settled/scored yet. Lower is better.

| Market type | Settled | Model Brier | Book Brier | Model log loss | Book log loss | Avg hours before expiry |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| crypto binary | 22 | 0.1590 | 0.1537 | 0.4799 | 0.4840 | 12.1 |
| crypto daily | 13 | 0.2128 | 0.2158 | 0.5994 | 0.6099 | 12.1 |
| crypto daily (fox VWAP) | 38 | 0.0909 | 0.1095 | 0.3079 | 0.3626 | 6.3 |
| stock/index binary | 2 | 0.1623 | 0.1512 | 0.4926 | 0.4634 | 6.5 |
| **all** | 75 | 0.1339 | 0.1420 | 0.4138 | 0.4438 | |

- **Trend-tilt A/B test:** on. Group B moves S by 0.5 x the perp's last 30-min return (fair change capped at 3c); group A gets no tilt. Groups are fixed per market by a hash of the outcome id; fills and markets from before the test are not counted.

| Group | Fills (shares) | Avg +30m markout | Settled markets | Model Brier | Book Brier |
| :--- | ---: | ---: | ---: | ---: | ---: |
| A control | 5 (30) | -8.20c (n=5) | 33 | 0.1645 | 0.1748 |
| B trend tilt | 4 (16) | -3.54c (n=4) | 30 | 0.1086 | 0.1211 |

- **Auto-tuning:** on, gated. Width needs 30 graded fills per type (range 0.8-2, <= 0.1/day); vol blend needs 20 settlements per type (range 0.3-0.7, <= 0.05/day).

| Market type | Width x | Realized-vol weight | Graded fills (gate) | Avg +30m markout | Settlements (gate) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| crypto daily | 1.00 | 0.50 | 6/30 | -4.65c | 12/20 |
| crypto binary | 1.00 | 0.60 | 0/30 | n/a | 20/20 |
| stock/index binary | 1.00 | 0.50 | 12/30 | -5.67c | 2/20 |
| crypto daily (fox VWAP) | 1.00 | 0.60 | 4/30 | -8.87c | 38/20 |

Tuning changes (latest 10):
- 01-02 00:03 UTC crypto binary vol_w 0.55 -> 0.6: realized-vol fair Brier 0.1455 beats book-implied 0.1652 over 20 settlements: more realized
- 01-01 21:18 UTC crypto binary vol_w 0.5 -> 0.55: realized-vol fair Brier 0.1455 beats book-implied 0.1652 over 20 settlements: more realized
- 01-01 00:02 UTC crypto daily (fox VWAP) vol_w 0.55 -> 0.6: realized-vol fair Brier 0.0619 beats book-implied 0.0721 over 27 settlements: more realized
- 12-31 21:02 UTC crypto daily (fox VWAP) vol_w 0.5 -> 0.55: realized-vol fair Brier 0.0664 beats book-implied 0.0764 over 25 settlements: more realized

Today's runs: [2027-01-02.md](2027-01-02.md).
