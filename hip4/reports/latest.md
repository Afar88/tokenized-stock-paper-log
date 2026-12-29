# HIP-4 paper market-maker: latest run

Run 40 at 2026-12-29 05:13 UTC. **Paper only**: public data, no keys, no orders.

- **Status:** OK
- **Market:** #91871 xyz:XYZ100 >= 27911 at 12-29 21:00 UTC (out)
- **Description:** `perp:xyz:XYZ100|priceDescription:xyz:XYZ100-USDC perp mark|seconds:60|threshold:27911|time:20261229-2100`
- **Model:** perp 27939.5, sigma 19.5% (realized 15.0%, book-implied 17.3%), fair 54.8c (band 53.0c-56.4c), fee x2
- **Book:** 54.5c / 56.3c; half-width 1.7c
- **Quotes posted:** none
- **Fills this run:** none
- **Inventory:** #91871 19 NO @ 54.3c
- **Equity:** $28.16 vs $30.00 start ($-1.84); cash $19.68, inventory $8.48
- **PnL:** realized $+0.00 (after fees), unrealized $-1.84; fees paid $0.0000
- **Drawdown guard:** ok
- **Notes:** #91871 reducing order $8.93 below $10 minimum; #91871 top-up would break the exposure cap; holding

## Why markets were skipped (this run)

| Reason | Markets |
| :--- | ---: |
| type sports | 183 |
| 24h volume < $500 | 88 |
| type other | 39 |
| averaged-price settlement | 36 |
| type touch | 30 |
| type range/scalar | 29 |
| under 6h to expiry | 19 |
| type external-feed | 8 |

Today's runs: [2026-12-29.md](2026-12-29.md).
