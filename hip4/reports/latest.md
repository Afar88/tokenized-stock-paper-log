# HIP-4 paper market-maker: latest run

Run 3456 at 2026-12-31 21:42 UTC. **Paper only**: no wallet, no real orders.

- **Status:** OK
- **Markets worked:** 3 of max 8
- **Quotes resting:** 6 (6 new, 0 kept from earlier runs)
- **Fills this run:** none
- **Inventory:** flat
- **Equity:** $11.05 vs $30.00 start ($-18.95); cash $11.05, inventory $0.00
- **PnL:** realized $-18.95 (after fees), unrealized $+0.00; fees paid $0.0178
- **Drawdown guard:** ok
- **Trading rules:** on; US regular session closed (after the close); next macro release NFP 2027-01-08 08:30 ET (crypto/index pause ±30/30 min); shock pauses: none
- **Headlines:** 8 checked, 0 flagged, pauses active: none

## Markets

| Market | State | Fair (band) | Book | Quotes | Position | Cost basis | Buying reserved | Inventory skew | Trend A/B |
| :--- | :--- | ---: | :--- | :--- | :--- | ---: | ---: | ---: | :--- |
| #87663 HYPE >= 70 at 01-01 21:00 UTC (skew) | quote | 71.6c (64.4c-78.0c) | 60.2c / 76.6c | bid 5 @ 60.3c (open), ask 14 @ 78.5c (open) | flat | $0.00 | $6.02 | 0 | A control (perp +0.48%) |
| #96343 BTC >= 48500 at 01-01 21:00 UTC (out) | quote | 80.1c (71.0c-87.2c) | 80.0c / 85.1c | bid 2 @ 72.0c (open), ask 9 @ 88.2c (open) | flat | $0.00 | $2.50 | 0 | A control (perp +0.49%) |
| #86963 BTC >= 50000 at 01-01 08:00 UTC (skew) | quote | 23.3c (16.7c-31.1c) | 16.0c / 24.0c | bid 7 @ 16.1c (open), ask 2 @ 30.6c (open) | flat | $0.00 | $2.51 | 0 | A control (perp +0.49%) |

- **#87663 model:** perp 71.2205, sigma 57.1% (realized 61.5%, book-implied 52.8%, realized weight 0.50), half-width 6.8c (width x1.00), fee x2; type crypto binary; competition score 2.5 (1 bot/two-sided makers); `perp:HYPE|priceDescription:the Hyperliquid HYPE perp trade|seconds:90|threshold:70|time:20270101-2100`
- **#96343 model:** perp 49457, sigma 44.2% (realized 46.1%, book-implied 42.4%, realized weight 0.50), half-width 8.1c (width x1.00), fee x2; type crypto binary; competition score 1.448 (1 bot/two-sided makers); `perp:BTC|priceDescription:BTC-USDC perp mark|seconds:60|threshold:48500|time:20270101-2100`
- **#86963 model:** perp 49457, sigma 44.2% (realized 46.1%, book-implied 42.4%, realized weight 0.50), half-width 7.2c (width x1.00), fee x2; type crypto binary; competition score 1.333 (1 bot/two-sided makers); `perp:BTC|priceDescription:the Hyperliquid BTC perp trade (weekly)|seconds:90|threshold:50000|time:20270101-0800`

## Competition filter (this run)

Not-held markets that passed the other filters, scored on public prints of the last 6h. Skip when the spread is under 2c or 2+ known-bot / two-sided-maker addresses traded.

| Market | Spread | Prints | Known bots | Two-sided makers | Score | Result |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| #94856 xyz:XYZ100 >= 27440 at 01-06 21:00 UTC (skew) | 11.4c | 4 | 0 | 0 | 3.804 | ok |
| #91862 xyz:XYZ100 >= 27405 at 01-04 21:00 UTC (skew) | 10.8c | 2 | 0 | 0 | 3.609 | ok |
| #94859 xyz:SP500 >= 7315 at 01-06 21:00 UTC (skew) | 8.3c | 20 | 0 | 0 | 2.775 | ok |
| #87663 HYPE >= 70 at 01-01 21:00 UTC (skew) | 16.4c | 2 | 1 | 0 | 2.5 | ok |
| #94858 xyz:SP500 >= 7240 at 01-06 21:00 UTC (skew) | 6.6c | 20 | 0 | 0 | 2.184 | ok |
| #87798 xyz:CL >= 84 at 01-08 21:00 UTC (skew) | 6.4c | 8 | 0 | 0 | 2.136 | ok |
| #96343 BTC >= 48500 at 01-01 21:00 UTC (out) | 5.1c | 16 | 1 | 1 | 1.448 | ok |
| #86963 BTC >= 50000 at 01-01 08:00 UTC (skew) | 8.0c | 4 | 1 | 0 | 1.333 | ok |
| #96361 HYPE >= 72 at 01-01 21:00 UTC (out) | 1.9c | 20 | 2 | 3 | 0.259 | competition: spread under 2c |
| #96360 HYPE >= 71 at 01-01 21:00 UTC (out) | 1.6c | 20 | 2 | 2 | 0.233 | competition: spread under 2c |
| #96344 BTC >= 49000 at 01-01 21:00 UTC (out) | 0.7c | 20 | 2 | 1 | 0.132 | competition: spread under 2c |

## Why markets were skipped (this run)

| Reason | Markets |
| :--- | ---: |
| type sports | 178 |
| 24h volume < $200 | 125 |
| type other | 41 |
| type range/scalar | 29 |
| type touch | 27 |
| under 6h to expiry | 20 |
| empty/one-sided book | 13 |
| same-day stock/index/commodity strike | 12 |
| competition: spread under 2c | 3 |
| US hours: after the close | 5 |

## Self-grading

- **Fills graded:** 21 of 21 fills (147 shares) have at least one timed markout; timed horizons ok 60, pending 0, missing 3. Markout = PnL per share vs our fill price, from our side, against the later book mid (share-weighted).

| Market type | Side | +10m | +30m | +60m | At settlement |
| :--- | :--- | ---: | ---: | ---: | ---: |
| crypto daily | ask (sold YES / bought NO) | -3.25c (n=2) | -3.44c (n=3) | -3.24c (n=3) | -44.61c (n=3) |
| crypto daily | bid (bought YES) | +0.97c (n=1) | -5.05c (n=2) | -9.19c (n=2) | -23.84c (n=2) |
| crypto daily (fox VWAP) | ask (sold YES / bought NO) | -8.69c (n=1) | -7.01c (n=1) | -10.33c (n=1) | -46.86c (n=1) |
| crypto daily (fox VWAP) | bid (bought YES) | -7.26c (n=3) | -9.56c (n=3) | -13.31c (n=3) | -10.32c (n=3) |
| stock/index binary | ask (sold YES / bought NO) | +0.74c (n=4) | -2.96c (n=4) | -3.37c (n=4) | +43.23c (n=4) |
| stock/index binary | bid (bought YES) | -3.44c (n=7) | -7.29c (n=8) | -7.74c (n=8) | -34.12c (n=8) |
| **all** |  | -2.53c (n=18) | -5.88c (n=21) | -7.00c (n=21) | -12.88c (n=21) |

- **Calibration:** 48 settled markets scored (model fair and book mid from our last snapshot before expiry); 19 priced markets not settled/scored yet. Lower is better.

| Market type | Settled | Model Brier | Book Brier | Model log loss | Book log loss | Avg hours before expiry |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| crypto binary | 12 | 0.1039 | 0.0864 | 0.3461 | 0.3266 | 11.0 |
| crypto daily | 7 | 0.1527 | 0.1451 | 0.4701 | 0.4564 | 9.3 |
| crypto daily (fox VWAP) | 27 | 0.0653 | 0.0741 | 0.2460 | 0.2787 | 4.6 |
| stock/index binary | 2 | 0.1623 | 0.1512 | 0.4926 | 0.4634 | 6.5 |
| **all** | 48 | 0.0917 | 0.0908 | 0.3140 | 0.3243 | |

- **Trend-tilt A/B test:** on. Group B moves S by 0.5 x the perp's last 30-min return (fair change capped at 3c); group A gets no tilt. Groups are fixed per market by a hash of the outcome id; fills and markets from before the test are not counted.

| Group | Fills (shares) | Avg +30m markout | Settled markets | Model Brier | Book Brier |
| :--- | ---: | ---: | ---: | ---: | ---: |
| A control | 4 (22) | -8.87c (n=4) | 17 | 0.1218 | 0.1190 |
| B trend tilt | 4 (16) | -3.54c (n=4) | 19 | 0.0513 | 0.0572 |

- **Auto-tuning:** on, gated. Width needs 30 graded fills per type (range 0.8-2, <= 0.1/day); vol blend needs 20 settlements per type (range 0.3-0.7, <= 0.05/day).

| Market type | Width x | Realized-vol weight | Graded fills (gate) | Avg +30m markout | Settlements (gate) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| crypto daily | 1.00 | 0.50 | 5/30 | -4.12c | 6/20 |
| crypto binary | 1.00 | 0.50 | 0/30 | n/a | 10/20 |
| stock/index binary | 1.00 | 0.50 | 12/30 | -5.67c | 2/20 |
| crypto daily (fox VWAP) | 1.00 | 0.55 | 4/30 | -8.87c | 27/20 |

Tuning changes (latest 10):
- 12-31 21:02 UTC crypto daily (fox VWAP) vol_w 0.5 -> 0.55: realized-vol fair Brier 0.0664 beats book-implied 0.0764 over 25 settlements: more realized

Today's runs: [2026-12-31.md](2026-12-31.md).
