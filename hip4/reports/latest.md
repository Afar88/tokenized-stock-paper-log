# HIP-4 paper market-maker: latest run

Run 72 at 2026-12-29 10:13 UTC. **Paper only**: public data, no keys, no orders.

- **Status:** OK
- **Markets worked:** 3 of max 3
- **Quotes resting:** 5 (1 new, 4 kept from earlier runs)
- **Fills this run:** none
- **Inventory:** #91871 25 NO @ 58.0c
- **Equity:** $31.26 vs $30.00 start ($+1.26); cash $15.69, inventory $15.57
- **PnL:** realized $+0.17 (after fees), unrealized $+1.09; fees paid $0.0054
- **Drawdown guard:** ok

## Markets

| Market | State | Fair (band) | Book | Quotes | Position | Cost basis | Buying reserved |
| :--- | :--- | ---: | :--- | :--- | :--- | ---: | ---: |
| #91871 xyz:XYZ100 >= 27911 at 12-29 21:00 UTC (out) | reduce | 34.8c (30.2c-39.6c) | 36.5c / 38.9c | bid 25 @ 29.7c (reduce, kept) | 25 NO @ 58.0c | $14.49 | $0.00 |
| #92470 ETH >= 1577 at 12-30 06:00 UTC (daily) | quote | 30.4c (24.9c-36.2c) | 27.8c / 32.9c | ask 5 @ 35.6c (open, kept), bid 13 @ 24.7c (open) | flat | $0.00 | $6.43 |
| #92468 BTC >= 49030 at 12-30 06:00 UTC (daily) | quote | 35.3c (31.0c-39.7c) | 32.9c / 33.0c | bid 10 @ 31.2c (open, kept), ask 5 @ 39.8c (open, kept) | flat | $0.00 | $6.13 |

- **#91871 model:** perp 27834.5, sigma 20.2% (realized 15.0%, book-implied 25.3%), half-width 4.7c, fee x2; `perp:xyz:XYZ100|priceDescription:xyz:XYZ100-USDC perp mark|seconds:60|threshold:27911|time:20261229-2100`
- **#92470 model:** perp 1557.85, sigma 51.3% (realized 51.3%, book-implied 51.2%), half-width 5.7c, fee x1; `class:priceBinary|underlying:ETH|expiry:20261230-0600|targetPrice:1577|period:1d`
- **#92468 model:** perp 48610, sigma 49.6% (realized 53.4%, book-implied 45.8%), half-width 4.3c, fee x1; `class:priceBinary|underlying:BTC|expiry:20261230-0600|targetPrice:49030|period:1d`

## Why markets were skipped (this run)

| Reason | Markets |
| :--- | ---: |
| type sports | 177 |
| 24h volume < $500 | 90 |
| type other | 39 |
| averaged-price settlement | 36 |
| type touch | 30 |
| type range/scalar | 29 |
| under 6h to expiry | 9 |
| type external-feed | 4 |

Today's runs: [2026-12-29.md](2026-12-29.md).
