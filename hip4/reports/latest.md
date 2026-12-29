# HIP-4 paper market-maker: latest run

Run 46 at 2026-12-29 06:13 UTC. **Paper only**: public data, no keys, no orders.

- **Status:** OK
- **Market:** #91871 xyz:XYZ100 >= 27911 at 12-29 21:00 UTC (out)
- **Description:** `perp:xyz:XYZ100|priceDescription:xyz:XYZ100-USDC perp mark|seconds:60|threshold:27911|time:20261229-2100`
- **Model:** perp 27952.5, sigma 19.4% (realized 14.9%, book-implied 19.4%), fair 57.2c (band 54.7c-59.7c), fee x2
- **Book:** 56.5c / 58.0c; half-width 2.5c
- **Quotes posted:** none
- **Fills this run:** none
- **Inventory:** #91871 19 NO @ 54.3c
- **Equity:** $27.80 vs $30.00 start ($-2.20); cash $19.68, inventory $8.12
- **PnL:** realized $+0.00 (after fees), unrealized $-2.20; fees paid $0.0000
- **Drawdown guard:** ok
- **Notes:** #91871 reducing order $8.61 below $10 minimum; #91871 top-up would break the exposure cap; holding

## Why markets were skipped (this run)

| Reason | Markets |
| :--- | ---: |
| type sports | 179 |
| 24h volume < $500 | 92 |
| type other | 39 |
| averaged-price settlement | 36 |
| type touch | 30 |
| type range/scalar | 29 |
| under 6h to expiry | 15 |
| type external-feed | 9 |

Today's runs: [2026-12-29.md](2026-12-29.md).
