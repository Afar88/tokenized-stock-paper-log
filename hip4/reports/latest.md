# HIP-4 paper market-maker: latest run

Run 111 at 2026-12-29 16:14 UTC. **Paper only**: no wallet, no real orders.

- **Status:** PAUSED
- **Markets worked:** 0 of max 3
- **Quotes resting:** 0 (0 new, 0 kept from earlier runs)
- **Fills this run:** none
- **Inventory:** #91995 25 YES @ 12.1c; #92468 10 YES @ 31.2c
- **Equity:** $24.25 vs $30.00 start ($-5.75); cash $21.71, inventory $2.54
- **PnL:** realized $-2.15 (after fees), unrealized $-3.60; fees paid $0.0151
- **Drawdown guard:** paused
- **Trading rules:** on; US regular session open; next macro release FOMC minutes 2026-12-30 14:00 ET (crypto/index pause ±30/30 min); shock pauses: none
- **Notes:** drawdown pause until 2026-12-30 15:23 UTC

## Why markets were skipped (this run)

| Reason | Markets |
| :--- | ---: |
| type sports | 177 |
| under 6h to expiry | 97 |
| 24h volume < $500 | 70 |
| type other | 39 |
| type touch | 30 |
| type range/scalar | 29 |
| type external-feed | 3 |
| crypto underlying not in list | 1 |

## Self-grading

- **Fills graded:** 13 of 13 fills (109 shares) have at least one timed markout; timed horizons ok 37, pending 1, missing 1. Markout = PnL per share vs our fill price, from our side, against the later book mid (share-weighted).

| Market type | Side | +10m | +30m | +60m | At settlement |
| :--- | :--- | ---: | ---: | ---: | ---: |
| crypto daily | bid (bought YES) | +0.97c (n=1) | -5.06c (n=1) | -9.66c (n=1) | n/a |
| stock/index binary | ask (sold YES / bought NO) | +0.74c (n=4) | -2.96c (n=4) | -3.37c (n=4) | n/a |
| stock/index binary | bid (bought YES) | -3.44c (n=7) | -7.29c (n=8) | -7.84c (n=7) | n/a |
| **all** |  | -1.07c (n=12) | -5.61c (n=13) | -6.09c (n=12) | n/a |

- **Calibration:** 1 settled markets scored (model fair and book mid from our last snapshot before expiry); 6 priced markets not settled/scored yet. Lower is better.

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
