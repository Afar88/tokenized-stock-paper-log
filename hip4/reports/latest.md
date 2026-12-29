# HIP-4 paper market-maker: latest run

Run 58 at 2026-12-29 08:13 UTC. **Paper only**: public data, no keys, no orders.

- **Status:** OK
- **Market:** #91871 xyz:XYZ100 >= 27911 at 12-29 21:00 UTC (out)
- **Description:** `perp:xyz:XYZ100|priceDescription:xyz:XYZ100-USDC perp mark|seconds:60|threshold:27911|time:20261229-2100`
- **Model:** perp 27935.5, sigma 19.2% (realized 14.8%, book-implied 14.1%), fair 54.6c (band 53.0c-56.2c), fee x2
- **Book:** 55.7c / 57.0c; half-width 1.6c
- **Quotes posted:** none
- **Fills this run:** none
- **Inventory:** #91871 19 NO @ 54.3c
- **Equity:** $27.97 vs $30.00 start ($-2.03); cash $19.68, inventory $8.29
- **PnL:** realized $+0.00 (after fees), unrealized $-2.03; fees paid $0.0000
- **Drawdown guard:** ok
- **Notes:** #91871 reducing order $8.95 below $10 minimum; #91871 top-up would break the exposure cap; holding

## Why markets were skipped (this run)

| Reason | Markets |
| :--- | ---: |
| type sports | 178 |
| 24h volume < $500 | 89 |
| type other | 39 |
| averaged-price settlement | 36 |
| type touch | 30 |
| type range/scalar | 29 |
| type external-feed | 9 |
| under 6h to expiry | 9 |

Today's runs: [2026-12-29.md](2026-12-29.md).
