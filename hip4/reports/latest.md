# HIP-4 paper market-maker: latest run

Run 97 at 2026-12-29 14:13 UTC. **Paper only**: public data, no keys, no orders.

- **Status:** OK
- **Markets worked:** 3 of max 3
- **Quotes resting:** 4 (4 new, 0 kept from earlier runs)
- **Fills this run:** none
- **Inventory:** #91871 25 NO @ 58.0c; #92468 10 YES @ 31.2c
- **Equity:** $29.18 vs $30.00 start ($-0.82); cash $12.57, inventory $16.61
- **PnL:** realized $+0.17 (after fees), unrealized $-0.99; fees paid $0.0054
- **Drawdown guard:** ok
- **Trading rules:** on; US regular session closed (before the open); next macro release FOMC minutes 2026-12-30 14:00 ET (crypto/index pause ±30/30 min); shock pauses: none
- **Notes:** #91871 outside US regular hours (before the open): closing quotes only

## Markets

| Market | State | Fair (band) | Book | Quotes | Position | Cost basis | Buying reserved |
| :--- | :--- | ---: | :--- | :--- | :--- | ---: | ---: |
| #91871 xyz:XYZ100 >= 27911 at 12-29 21:00 UTC (out) | reduce | 40.8c (37.9c-43.7c) | 41.1c / 42.1c | bid 25 @ 37.8c (reduce) | 25 NO @ 58.0c | $14.49 | $0.00 |
| #92468 BTC >= 49030 at 12-30 06:00 UTC (daily) | reduce | 23.0c (16.4c-30.8c) | 19.0c / 21.1c | ask 10 @ 30.3c (reduce) | 10 YES @ 31.2c | $3.12 | $0.00 |
| #92470 ETH >= 1577 at 12-30 06:00 UTC (daily) | quote | 19.6c (12.8c-28.1c) | 17.3c / 20.8c | bid 26 @ 11.9c (open), ask 5 @ 27.3c (open) | flat | $0.00 | $6.73 |

- **#91871 model:** perp 27876.5, sigma 19.3% (realized 14.9%, book-implied 21.2%, realized weight 0.50), half-width 2.9c (width x1.00), fee x2; `perp:xyz:XYZ100|priceDescription:xyz:XYZ100-USDC perp mark|seconds:60|threshold:27911|time:20261229-2100`
- **#92468 model:** perp 48318.5, sigma 47.3% (realized 53.1%, book-implied 41.5%, realized weight 0.50), half-width 7.2c (width x1.00), fee x1; `class:priceBinary|underlying:BTC|expiry:20261230-0600|targetPrice:49030|period:1d`
- **#92470 model:** perp 1549.05, sigma 49.9% (realized 51.1%, book-implied 48.6%, realized weight 0.50), half-width 7.6c (width x1.00), fee x1; `class:priceBinary|underlying:ETH|expiry:20261230-0600|targetPrice:1577|period:1d`

## Why markets were skipped (this run)

| Reason | Markets |
| :--- | ---: |
| type sports | 177 |
| 24h volume < $500 | 87 |
| type other | 39 |
| averaged-price settlement | 36 |
| type touch | 30 |
| type range/scalar | 29 |
| under 6h to expiry | 11 |
| type external-feed | 3 |

## Self-grading

- **Fills graded:** 8 of 8 fills (59 shares) have at least one timed markout; timed horizons ok 24, pending 0, missing 0. Markout = PnL per share vs our fill price, from our side, against the later book mid (share-weighted).

| Market type | Side | +10m | +30m | +60m | At settlement |
| :--- | :--- | ---: | ---: | ---: | ---: |
| crypto daily | bid (bought YES) | +0.97c (n=1) | -5.06c (n=1) | -9.66c (n=1) | n/a |
| stock/index binary | ask (sold YES / bought NO) | +0.74c (n=4) | -2.96c (n=4) | -3.37c (n=4) | n/a |
| stock/index binary | bid (bought YES) | +2.39c (n=3) | -1.85c (n=3) | -6.50c (n=3) | n/a |
| **all** |  | +1.12c (n=8) | -3.09c (n=8) | -5.07c (n=8) | n/a |

- **Calibration:** 1 settled markets scored (model fair and book mid from our last snapshot before expiry); 5 priced markets not settled/scored yet. Lower is better.

| Market type | Settled | Model Brier | Book Brier | Model log loss | Book log loss | Avg hours before expiry |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| crypto daily | 1 | 0.0204 | 0.0179 | 0.1541 | 0.1437 | 6.1 |
| **all** | 1 | 0.0204 | 0.0179 | 0.1541 | 0.1437 | |

- **Auto-tuning:** on, gated. Width needs 30 graded fills per type (range 0.8-2, <= 0.1/day); vol blend needs 20 settlements per type (range 0.3-0.7, <= 0.05/day).

| Market type | Width x | Realized-vol weight | Graded fills (gate) | Avg +30m markout | Settlements (gate) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| crypto daily | 1.00 | 0.50 | 1/30 | -5.06c | 1/20 |
| crypto binary | 1.00 | 0.50 | 0/30 | n/a | 0/20 |
| stock/index binary | 1.00 | 0.50 | 7/30 | -2.69c | 0/20 |

Tuning changes: none yet.

Today's runs: [2026-12-29.md](2026-12-29.md).
