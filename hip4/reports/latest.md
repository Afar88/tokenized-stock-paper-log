# HIP-4 paper market-maker: latest run

Run 4 at 2026-12-28 23:13 UTC. **Paper only**: public data, no keys, no orders.

- **Status:** OK
- **Market:** #90905 SOL >= 59.1 at 12-29 06:00 UTC (daily)
- **Description:** `class:priceBinary|underlying:SOL|expiry:20261229-0600|targetPrice:59.1|period:1d`
- **Model:** perp 59.6005, sigma 53.5% (realized 58.3%, book-implied 48.6%), fair 71.2c (band 64.3c-77.4c), fee x1
- **Book:** 68.0c / 78.3c; half-width 6.5c
- **Quotes posted:** bid 16 @ 64.6c (open), ask 46 @ 78.2c (open)
- **Fills this run:** none
- **Inventory:** flat
- **Equity:** $30.00 vs $30.00 start ($+0.00); cash $30.00, inventory $0.00
- **PnL:** realized $+0.00 (after fees), unrealized $+0.00; fees paid $0.0000
- **Drawdown guard:** ok

## Why markets were skipped (this run)

| Reason | Markets |
| :--- | ---: |
| type sports | 185 |
| 24h volume < $500 | 108 |
| type other | 39 |
| averaged-price settlement | 36 |
| type touch | 30 |
| type range/scalar | 29 |
| under 6h to expiry | 9 |
| type external-feed | 5 |

Today's runs: [2026-12-28.md](2026-12-28.md).
