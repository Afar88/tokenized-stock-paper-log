# HIP-4 paper market-maker: latest run

Run 2 at 2026-12-28 23:07 UTC. **Paper only**: public data, no keys, no orders.

- **Status:** OK
- **Market:** #90905 SOL >= 59.1 at 12-29 06:00 UTC (daily)
- **Description:** `class:priceBinary|underlying:SOL|expiry:20261229-0600|targetPrice:59.1|period:1d`
- **Model:** perp 59.5265, sigma 55.9% (realized 58.3%, book-implied 53.4%), fair 67.4c (band 61.6c-72.8c), fee x1
- **Book:** 63.7c / 72.7c; half-width 5.6c
- **Quotes posted:** bid 17 @ 61.8c (open), ask 38 @ 73.1c (open)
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
