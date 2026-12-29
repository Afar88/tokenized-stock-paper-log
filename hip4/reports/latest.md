# HIP-4 paper market-maker: latest run

Run 22 at 2026-12-29 02:13 UTC. **Paper only**: public data, no keys, no orders.

- **Status:** OK
- **Market:** #91871 xyz:XYZ100 >= 27911 at 12-29 21:00 UTC (out)
- **Description:** `perp:xyz:XYZ100|priceDescription:xyz:XYZ100-USDC perp mark|seconds:60|threshold:27911|time:20261229-2100`
- **Model:** perp 27868.5, sigma 21.4% (realized 15.2%, book-implied 27.5%), fair 43.7c (band 41.7c-45.6c), fee x2
- **Book:** 44.5c / 45.5c; half-width 1.9c
- **Quotes posted:** bid 24 @ 41.7c (open), ask 19 @ 45.7c (open)
- **Fills this run:** none
- **Inventory:** flat
- **Equity:** $30.00 vs $30.00 start ($+0.00); cash $30.00, inventory $0.00
- **PnL:** realized $+0.00 (after fees), unrealized $+0.00; fees paid $0.0000
- **Drawdown guard:** ok

## Why markets were skipped (this run)

| Reason | Markets |
| :--- | ---: |
| type sports | 185 |
| 24h volume < $500 | 90 |
| type other | 39 |
| averaged-price settlement | 36 |
| type touch | 30 |
| type range/scalar | 29 |
| under 6h to expiry | 19 |
| type external-feed | 7 |

Today's runs: [2026-12-29.md](2026-12-29.md).
