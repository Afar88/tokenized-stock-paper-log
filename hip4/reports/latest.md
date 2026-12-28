# HIP-4 paper market-maker: latest run

Run 1 at 2026-12-28 23:05 UTC. **Paper only**: public data, no keys, no orders.

- **Status:** OK
- **Market:** #90905 SOL >= 59.1 at 12-29 06:00 UTC (daily)
- **Description:** `class:priceBinary|underlying:SOL|expiry:20261229-0600|targetPrice:59.1|period:1d`
- **Model:** perp 59.4875, sigma 62.1% (realized 58.3%, book-implied 65.9%), fair 64.3c (band 59.4c-68.9c), fee x1
- **Book:** 58.8c / 68.1c; half-width 4.8c
- **Quotes posted:** bid 17 @ 58.9c (open), ask 33 @ 69.1c (open)
- **Fills this run:** none
- **Inventory:** flat
- **Equity:** $30.00 vs $30.00 start ($+0.00); cash $30.00, inventory $0.00
- **PnL:** realized $+0.00 (after fees), unrealized $+0.00; fees paid $0.0000
- **Drawdown guard:** ok

## Why markets were skipped (this run)

| Reason | Markets |
| :--- | ---: |
| type sports | 185 |
| 24h volume < $500 | 109 |
| type other | 39 |
| averaged-price settlement | 36 |
| type touch | 30 |
| type range/scalar | 29 |
| under 6h to expiry | 9 |
| type external-feed | 5 |

Today's runs: [2026-12-28.md](2026-12-28.md).
