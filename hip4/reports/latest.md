# HIP-4 paper market-maker: latest run

Run 103 at 2026-12-29 15:13 UTC. **Paper only**: public data, no keys, no orders.

- **Status:** OK
- **Markets worked:** 3 of max 3
- **Quotes resting:** 5 (5 new, 0 kept from earlier runs)
- **Fills this run:** none
- **Inventory:** #92468 10 YES @ 31.2c
- **Equity:** $26.72 vs $30.00 start ($-3.28); cash $24.73, inventory $1.99
- **PnL:** realized $-2.15 (after fees), unrealized $-1.13; fees paid $0.0151
- **Drawdown guard:** ok
- **Trading rules:** on; US regular session open; next macro release FOMC minutes 2026-12-30 14:00 ET (crypto/index pause ±30/30 min); shock pauses: none

## Markets

| Market | State | Fair (band) | Book | Quotes | Position | Cost basis | Buying reserved |
| :--- | :--- | ---: | :--- | :--- | :--- | ---: | ---: |
| #92468 BTC >= 49030 at 12-30 06:00 UTC (daily) | reduce | 20.7c (13.9c-29.0c) | 19.0c / 20.8c | ask 10 @ 28.3c (reduce) | 10 YES @ 31.2c | $3.12 | $0.00 |
| #92470 ETH >= 1577 at 12-30 06:00 UTC (daily) | quote | 15.3c (8.7c-24.5c) | 11.1c / 18.7c | bid 41 @ 7.4c (open), ask 4 @ 23.3c (open) | flat | $0.00 | $6.10 |
| #91995 xyz:GOLD >= 3597.1 at 12-29 22:00 UTC (out) | quote | 19.9c (13.1c-28.6c) | 15.5c / 18.5c | bid 25 @ 12.1c (open), ask 5 @ 27.8c (open) | flat | $0.00 | $6.63 |

- **#92468 model:** perp 48200.5, sigma 51.5% (realized 53.2%, book-implied 49.8%, realized weight 0.50), half-width 7.5c (width x1.00), fee x1; `class:priceBinary|underlying:BTC|expiry:20261230-0600|targetPrice:49030|period:1d`
- **#92470 model:** perp 1544.35, sigma 50.4% (realized 51.3%, book-implied 49.4%, realized weight 0.50), half-width 7.9c (width x1.00), fee x1; `class:priceBinary|underlying:ETH|expiry:20261230-0600|targetPrice:1577|period:1d`
- **#91995 model:** perp 3579.45, sigma 21.0% (realized 16.2%, book-implied 18.6%, realized weight 0.50), half-width 7.8c (width x1.00), fee x2; `perp:xyz:GOLD|priceDescription:xyz:GOLD-USDC perp mark|seconds:60|threshold:3597.1|time:20261229-2200`

## Why markets were skipped (this run)

| Reason | Markets |
| :--- | ---: |
| type sports | 177 |
| 24h volume < $500 | 72 |
| under 6h to expiry | 51 |
| type other | 39 |
| averaged-price settlement | 36 |
| type touch | 30 |
| type range/scalar | 29 |
| type external-feed | 3 |

## Self-grading

- **Fills graded:** 12 of 12 fills (84 shares) have at least one timed markout; timed horizons ok 28, pending 8, missing 0. Markout = PnL per share vs our fill price, from our side, against the later book mid (share-weighted).

| Market type | Side | +10m | +30m | +60m | At settlement |
| :--- | :--- | ---: | ---: | ---: | ---: |
| crypto daily | bid (bought YES) | +0.97c (n=1) | -5.06c (n=1) | -9.66c (n=1) | n/a |
| stock/index binary | ask (sold YES / bought NO) | +0.74c (n=4) | -2.96c (n=4) | -3.37c (n=4) | n/a |
| stock/index binary | bid (bought YES) | -3.44c (n=7) | -1.85c (n=3) | -6.50c (n=3) | n/a |
| **all** |  | -1.07c (n=12) | -3.09c (n=8) | -5.07c (n=8) | n/a |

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
| stock/index binary | 1.00 | 0.50 | 7/30 | -2.69c | 0/20 |

Tuning changes: none yet.

Today's runs: [2026-12-29.md](2026-12-29.md).
