# HIP-4 paper market-maker: latest run

Run 64 at 2026-12-29 09:13 UTC. **Paper only**: public data, no keys, no orders.

- **Status:** OK
- **Market:** #91871 xyz:XYZ100 >= 27911 at 12-29 21:00 UTC (out)
- **Description:** `perp:xyz:XYZ100|priceDescription:xyz:XYZ100-USDC perp mark|seconds:60|threshold:27911|time:20261229-2100`
- **Model:** perp 27890.5, sigma 19.3% (realized 14.9%, book-implied n/a), fair 45.7c (band 44.4c-47.0c), fee x2
- **Book:** 47.1c / 48.7c; half-width 1.5c
- **Quotes posted:** bid 19 @ 44.2c (reduce)
- **Fills this run:** none
- **Inventory:** #91871 19 NO @ 54.3c
- **Equity:** $29.58 vs $30.00 start ($-0.42); cash $19.68, inventory $9.90
- **PnL:** realized $+0.00 (after fees), unrealized $-0.42; fees paid $0.0000
- **Drawdown guard:** ok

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
