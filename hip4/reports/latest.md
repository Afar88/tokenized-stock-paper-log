# HIP-4 paper market-maker: latest run

Run 2556 at 2026-12-31 15:12 UTC. **Paper only**: no wallet, no real orders.

- **Status:** OK
- **Markets worked:** 2 of max 8
- **Quotes resting:** 4 (2 new, 2 kept from earlier runs)
- **Fills this run:** none
- **Inventory:** flat
- **Equity:** $15.51 vs $30.00 start ($-14.49); cash $15.51, inventory $0.00
- **PnL:** realized $-14.49 (after fees), unrealized $+0.00; fees paid $0.0153
- **Drawdown guard:** ok
- **Trading rules:** on; US regular session open; next macro release NFP 2027-01-08 08:30 ET (crypto/index pause ±30/30 min); shock pauses: #94892 until 15:27 UTC (BTC perp moved 1.06% in 10 min (> 1%)); #87663 until 15:27 UTC (HYPE perp moved 1.05% in 10 min (> 1%)); #94834 until 15:27 UTC (HYPE perp moved 1.05% in 10 min (> 1%)); #95424 until 15:27 UTC (SOL perp moved 1.51% in 10 min (> 1%)); #95423 until 15:27 UTC (ETH perp moved 1.04% in 10 min (> 1%)); #86963 until 15:27 UTC (BTC perp moved 1.06% in 10 min (> 1%)); #94839 until 15:27 UTC (BTC perp moved 1.06% in 10 min (> 1%)); #94841 until 15:27 UTC (BTC perp moved 1.06% in 10 min (> 1%)); #94829 until 15:27 UTC (ETH perp moved 1.04% in 10 min (> 1%)); #86967 until 15:27 UTC (BTC perp moved 1.06% in 10 min (> 1%))
- **Headlines:** 4 checked, 0 flagged, pauses active: none

## Markets

| Market | State | Fair (band) | Book | Quotes | Position | Cost basis | Buying reserved | Inventory skew | Trend A/B |
| :--- | :--- | ---: | :--- | :--- | :--- | ---: | ---: | ---: | :--- |
| #94859 xyz:SP500 >= 7315 at 01-06 21:00 UTC (skew) | quote | 44.0c (41.4c-46.7c) | 44.1c / 50.6c | bid 8 @ 41.3c (open, kept), ask 7 @ 50.5c (open, kept) | flat | $0.00 | $6.77 | 0 | B tilt +2.75c (perp +0.18%) |
| #94856 xyz:XYZ100 >= 27440 at 01-06 21:00 UTC (skew) | quote | 46.5c (45.6c-47.3c) | 49.5c / 53.4c | bid 7 @ 44.9c (open), ask 7 @ 53.3c (open) | flat | $0.00 | $6.41 | 0 | A control (perp +0.17%) |

- **#94859 model:** perp 7294.45, sigma 10.1% (realized 7.8%, book-implied n/a, realized weight 0.50), half-width 2.7c (width x1.00), fee x2; type stock/index binary; competition score 2.14 (0 bot/two-sided makers); `perp:xyz:SP500|priceDescription:the Hyperliquid xyz:SP500 perp trade|seconds:90|threshold:7315|time:20270106-2100`
- **#94856 model:** perp 27394.5, sigma 16.5% (realized 12.7%, book-implied n/a, realized weight 0.50), half-width 1.5c (width x1.00), fee x2; type stock/index binary; competition score 1.272 (0 bot/two-sided makers); `perp:xyz:XYZ100|priceDescription:the Hyperliquid xyz:XYZ100 perp trade|seconds:90|threshold:27440|time:20270106-2100`

## Competition filter (this run)

Not-held markets that passed the other filters, scored on public prints of the last 6h. Skip when the spread is under 2c or 2+ known-bot / two-sided-maker addresses traded.

| Market | Spread | Prints | Known bots | Two-sided makers | Score | Result |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| #87663 HYPE >= 70 at 01-01 21:00 UTC (skew) | 13.2c | 8 | 0 | 0 | 8.8 | ok |
| #95423 ETH >= 1654.1 at 01-01 06:00 UTC (daily) | 6.9c | 20 | 0 | 1 | 2.303 | ok |
| #94859 xyz:SP500 >= 7315 at 01-06 21:00 UTC (skew) | 6.4c | 42 | 0 | 0 | 2.14 | ok |
| #86963 BTC >= 50000 at 01-01 08:00 UTC (skew) | 9.9c | 8 | 0 | 1 | 1.886 | ok |
| #94839 BTC >= 50000 at 12-31 21:00 UTC (fox 60s VWAP) | 5.2c | 20 | 0 | 0 | 1.722 | ok |
| #94856 xyz:XYZ100 >= 27440 at 01-06 21:00 UTC (skew) | 3.8c | 16 | 0 | 0 | 1.272 | ok |
| #95424 SOL >= 61.315 at 01-01 06:00 UTC (daily) | 3.3c | 16 | 0 | 1 | 0.936 | ok |
| #94841 BTC >= 50500 at 12-31 21:00 UTC (fox 60s VWAP) | 2.5c | 16 | 0 | 1 | 0.846 | ok |
| #94829 ETH >= 1640 at 12-31 21:00 UTC (fox 60s VWAP) | 2.7c | 20 | 0 | 1 | 0.305 | ok |
| #86967 BTC >= 52000 at 01-01 08:00 UTC (skew) | 12.3c | 0 | 0 | 0 | 0 | ok |
| #91882 xyz:SP500 >= 7345 at 01-04 21:00 UTC (skew) | 6.1c | 0 | 0 | 0 | 0 | ok |
| #94860 xyz:SP500 >= 7390 at 01-06 21:00 UTC (skew) | 6.1c | 0 | 0 | 0 | 0 | ok |
| #95419 BTC >= 51408 at 01-01 06:00 UTC (daily) | 1.6c | 20 | 0 | 1 | 0.547 | competition: spread under 2c |

## Why markets were skipped (this run)

| Reason | Markets |
| :--- | ---: |
| type sports | 178 |
| under 6h to expiry | 75 |
| 24h volume < $200 | 75 |
| type other | 41 |
| type range/scalar | 29 |
| type touch | 27 |
| empty/one-sided book | 12 |
| same-day stock/index/commodity strike | 9 |
| competition: spread under 2c | 1 |
| shock breaker: pause | 8 |

## Self-grading

- **Fills graded:** 17 of 17 fills (125 shares) have at least one timed markout; timed horizons ok 48, pending 0, missing 3. Markout = PnL per share vs our fill price, from our side, against the later book mid (share-weighted).

| Market type | Side | +10m | +30m | +60m | At settlement |
| :--- | :--- | ---: | ---: | ---: | ---: |
| crypto daily | ask (sold YES / bought NO) | -3.25c (n=2) | -3.44c (n=3) | -3.24c (n=3) | -44.61c (n=3) |
| crypto daily | bid (bought YES) | +0.97c (n=1) | -5.05c (n=2) | -9.19c (n=2) | -23.84c (n=2) |
| stock/index binary | ask (sold YES / bought NO) | +0.74c (n=4) | -2.96c (n=4) | -3.37c (n=4) | +43.23c (n=4) |
| stock/index binary | bid (bought YES) | -3.44c (n=7) | -7.29c (n=8) | -7.74c (n=8) | -34.12c (n=8) |
| **all** |  | -1.38c (n=14) | -5.35c (n=17) | -6.04c (n=17) | -11.58c (n=17) |

- **Calibration:** 38 settled markets scored (model fair and book mid from our last snapshot before expiry); 6 priced markets not settled/scored yet. Lower is better.

| Market type | Settled | Model Brier | Book Brier | Model log loss | Book log loss | Avg hours before expiry |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| crypto binary | 12 | 0.1039 | 0.0864 | 0.3461 | 0.3266 | 11.0 |
| crypto daily | 7 | 0.1527 | 0.1451 | 0.4701 | 0.4564 | 9.3 |
| crypto daily (fox VWAP) | 17 | 0.0941 | 0.1028 | 0.3222 | 0.3493 | 5.7 |
| stock/index binary | 2 | 0.1623 | 0.1512 | 0.4926 | 0.4634 | 6.5 |
| **all** | 38 | 0.1116 | 0.1080 | 0.3660 | 0.3679 | |

- **Trend-tilt A/B test:** on. Group B moves S by 0.5 x the perp's last 30-min return (fair change capped at 3c); group A gets no tilt. Groups are fixed per market by a hash of the outcome id; fills and markets from before the test are not counted.

| Group | Fills (shares) | Avg +30m markout | Settled markets | Model Brier | Book Brier |
| :--- | ---: | ---: | ---: | ---: | ---: |
| A control | 0 (0) | n/a (n=0) | 11 | 0.1825 | 0.1742 |
| B trend tilt | 4 (16) | -3.54c (n=4) | 15 | 0.0583 | 0.0627 |

- **Auto-tuning:** on, gated. Width needs 30 graded fills per type (range 0.8-2, <= 0.1/day); vol blend needs 20 settlements per type (range 0.3-0.7, <= 0.05/day).

| Market type | Width x | Realized-vol weight | Graded fills (gate) | Avg +30m markout | Settlements (gate) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| crypto daily | 1.00 | 0.50 | 5/30 | -4.12c | 6/20 |
| crypto binary | 1.00 | 0.50 | 0/30 | n/a | 10/20 |
| stock/index binary | 1.00 | 0.50 | 12/30 | -5.67c | 2/20 |
| crypto daily (fox VWAP) | 1.00 | 0.50 | 0/30 | n/a | 17/20 |

Tuning changes: none yet.

Today's runs: [2026-12-31.md](2026-12-31.md).
