# HIP-4 paper market-maker: latest run

Run 3300 at 2026-12-31 20:12 UTC. **Paper only**: no wallet, no real orders.

- **Status:** OK
- **Markets worked:** 5 of max 8
- **Quotes resting:** 6 (2 new, 4 kept from earlier runs)
- **Fills this run:** none
- **Inventory:** #94827 7 YES @ 47.0c; #94839 3 YES @ 41.0c
- **Equity:** $12.91 vs $30.00 start ($-17.09); cash $11.05, inventory $1.87
- **PnL:** realized $-14.43 (after fees), unrealized $-2.65; fees paid $0.0178
- **Drawdown guard:** ok
- **Trading rules:** on; US regular session open; next macro release NFP 2027-01-08 08:30 ET (crypto/index pause ±30/30 min); shock pauses: none
- **Headlines:** 5 checked, 0 flagged, pauses active: none
- **Notes:** #94839 empty/one-sided book; marked at cost; #94827 past the quote cutoff; holding to settlement; #94839 past the quote cutoff; holding to settlement

## Markets

| Market | State | Fair (band) | Book | Quotes | Position | Cost basis | Buying reserved | Inventory skew | Trend A/B |
| :--- | :--- | ---: | :--- | :--- | :--- | ---: | ---: | ---: | :--- |
| #94827 ETH >= 1600 at 12-31 21:00 UTC (fox 60s VWAP) | hold to settlement | n/a | n/a | none | 7 YES @ 47.0c | $3.29 | $0.00 | n/a | A control (perp n/a) |
| #94839 BTC >= 50000 at 12-31 21:00 UTC (fox 60s VWAP) | hold to settlement | n/a | n/a | none | 3 YES @ 41.0c | $1.23 | $0.00 | n/a | A control (perp n/a) |
| #86963 BTC >= 50000 at 01-01 08:00 UTC (skew) | quote | 16.7c (9.9c-25.8c) | 8.9c / 19.4c | bid 36 @ 8.5c (open, kept), ask 4 @ 24.4c (open, kept) | flat | $0.00 | $6.08 | 0 | A control (perp -0.28%) |
| #94859 xyz:SP500 >= 7315 at 01-06 21:00 UTC (skew) | quote | 30.8c (24.9c-37.3c) | 27.4c / 36.2c | bid 5 @ 24.6c (open), ask 2 @ 37.1c (open) | flat | $0.00 | $2.49 | 0 | B tilt +2.26c (perp +0.20%) |
| #94856 xyz:XYZ100 >= 27440 at 01-06 21:00 UTC (skew) | quote | 36.9c (33.0c-40.8c) | 38.5c / 42.6c | bid 4 @ 32.8c (open, kept), ask 2 @ 42.9c (open, kept) | flat | $0.00 | $2.45 | 0 | A control (perp +0.33%) |

- **#86963 model:** perp 49269.5, sigma 41.8% (realized 46.1%, book-implied 37.6%, realized weight 0.50), half-width 7.9c (width x1.00), fee x2; type crypto binary; competition score 3 (1 bot/two-sided makers); `perp:BTC|priceDescription:the Hyperliquid BTC perp trade (weekly)|seconds:90|threshold:50000|time:20270101-0800`
- **#94859 model:** perp 7254.15, sigma 11.6% (realized 8.9%, book-implied 14.0%, realized weight 0.50), half-width 6.2c (width x1.00), fee x2; type stock/index binary; competition score 2.936 (0 bot/two-sided makers); `perp:xyz:SP500|priceDescription:the Hyperliquid xyz:SP500 perp trade|seconds:90|threshold:7315|time:20270106-2100`
- **#94856 model:** perp 27232.5, sigma 18.2% (realized 14.0%, book-implied n/a, realized weight 0.50), half-width 3.9c (width x1.00), fee x2; type stock/index binary; competition score 2.741 (0 bot/two-sided makers); `perp:xyz:XYZ100|priceDescription:the Hyperliquid xyz:XYZ100 perp trade|seconds:90|threshold:27440|time:20270106-2100`

## Competition filter (this run)

Not-held markets that passed the other filters, scored on public prints of the last 6h. Skip when the spread is under 2c or 2+ known-bot / two-sided-maker addresses traded.

| Market | Spread | Prints | Known bots | Two-sided makers | Score | Result |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| #86963 BTC >= 50000 at 01-01 08:00 UTC (skew) | 10.5c | 14 | 1 | 1 | 3 | ok |
| #94859 xyz:SP500 >= 7315 at 01-06 21:00 UTC (skew) | 8.8c | 20 | 0 | 0 | 2.936 | ok |
| #94856 xyz:XYZ100 >= 27440 at 01-06 21:00 UTC (skew) | 4.1c | 36 | 0 | 0 | 2.741 | ok |
| #94858 xyz:SP500 >= 7240 at 01-06 21:00 UTC (skew) | 6.4c | 20 | 0 | 0 | 2.133 | ok |
| #87798 xyz:CL >= 84 at 01-08 21:00 UTC (skew) | 6.3c | 8 | 0 | 0 | 2.101 | ok |
| #87663 HYPE >= 70 at 01-01 21:00 UTC (skew) | 12.6c | 2 | 1 | 0 | 2.1 | ok |
| #91862 xyz:XYZ100 >= 27405 at 01-04 21:00 UTC (skew) | 5.2c | 12 | 0 | 0 | 1.734 | ok |
| #87792 xyz:GOLD >= 3750 at 01-08 21:00 UTC (skew) | 6.3c | 8 | 0 | 1 | 1.674 | ok |

## Why markets were skipped (this run)

| Reason | Markets |
| :--- | ---: |
| type sports | 178 |
| under 6h to expiry | 86 |
| 24h volume < $200 | 50 |
| type other | 41 |
| under 1h to expiry | 34 |
| type range/scalar | 29 |
| type touch | 27 |
| empty/one-sided book | 10 |

## Self-grading

- **Fills graded:** 21 of 21 fills (147 shares) have at least one timed markout; timed horizons ok 60, pending 0, missing 3. Markout = PnL per share vs our fill price, from our side, against the later book mid (share-weighted).

| Market type | Side | +10m | +30m | +60m | At settlement |
| :--- | :--- | ---: | ---: | ---: | ---: |
| crypto daily | ask (sold YES / bought NO) | -3.25c (n=2) | -3.44c (n=3) | -3.24c (n=3) | -44.61c (n=3) |
| crypto daily | bid (bought YES) | +0.97c (n=1) | -5.05c (n=2) | -9.19c (n=2) | -23.84c (n=2) |
| crypto daily (fox VWAP) | ask (sold YES / bought NO) | -8.69c (n=1) | -7.01c (n=1) | -10.33c (n=1) | n/a |
| crypto daily (fox VWAP) | bid (bought YES) | -7.26c (n=3) | -9.56c (n=3) | -13.31c (n=3) | n/a |
| stock/index binary | ask (sold YES / bought NO) | +0.74c (n=4) | -2.96c (n=4) | -3.37c (n=4) | +43.23c (n=4) |
| stock/index binary | bid (bought YES) | -3.44c (n=7) | -7.29c (n=8) | -7.74c (n=8) | -34.12c (n=8) |
| **all** |  | -2.53c (n=18) | -5.88c (n=21) | -7.00c (n=21) | -11.58c (n=17) |

- **Calibration:** 38 settled markets scored (model fair and book mid from our last snapshot before expiry); 25 priced markets not settled/scored yet. Lower is better.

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
| A control | 4 (22) | -8.87c (n=4) | 11 | 0.1825 | 0.1742 |
| B trend tilt | 4 (16) | -3.54c (n=4) | 15 | 0.0583 | 0.0627 |

- **Auto-tuning:** on, gated. Width needs 30 graded fills per type (range 0.8-2, <= 0.1/day); vol blend needs 20 settlements per type (range 0.3-0.7, <= 0.05/day).

| Market type | Width x | Realized-vol weight | Graded fills (gate) | Avg +30m markout | Settlements (gate) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| crypto daily | 1.00 | 0.50 | 5/30 | -4.12c | 6/20 |
| crypto binary | 1.00 | 0.50 | 0/30 | n/a | 10/20 |
| stock/index binary | 1.00 | 0.50 | 12/30 | -5.67c | 2/20 |
| crypto daily (fox VWAP) | 1.00 | 0.50 | 4/30 | -8.87c | 17/20 |

Tuning changes: none yet.

Today's runs: [2026-12-31.md](2026-12-31.md).
