# HIP-4 paper market-maker: latest run

Run 4313 at 2027-01-01 08:12 UTC. **Paper only**: no wallet, no real orders.

- **Status:** OK
- **Markets worked:** 2 of max 8
- **Quotes resting:** 3 (2 new, 1 kept from earlier runs)
- **Fills this run:** none
- **Inventory:** #96901 8 NO @ 39.9c
- **Equity:** $10.58 vs $30.00 start ($-19.42); cash $7.86, inventory $2.72
- **PnL:** realized $-18.95 (after fees), unrealized $-0.47; fees paid $0.0178
- **Drawdown guard:** ok
- **Trading rules:** on; US regular session closed (NYSE holiday); next macro release NFP 2027-01-08 08:30 ET (crypto/index pause ±30/30 min); shock pauses: none
- **Headlines:** 4 checked, 0 flagged, pauses active: none

## Markets

| Market | State | Fair (band) | Book | Quotes | Position | Cost basis | Buying reserved | Inventory skew | Trend A/B |
| :--- | :--- | ---: | :--- | :--- | :--- | ---: | ---: | ---: | :--- |
| #96901 ETH >= 1592.2 at 01-02 06:00 UTC (daily) | reduce | 60.7c (56.9c-64.3c) | 56.9c / 75.1c | bid 8 @ 55.5c (reduce, kept) | 8 NO @ 39.9c | $3.19 | $0.00 | +2.32c (holding NO) | A control (perp +0.20%) |
| #96361 HYPE >= 72 at 01-01 21:00 UTC (out) | quote | 14.0c (7.6c-23.2c) | 5.7c / 25.5c | bid 52 @ 5.8c (open), ask 5 @ 25.4c (open) | flat | $0.00 | $6.75 | 0 | A control (perp -0.22%) |

- **#96901 model:** perp 1600.25, sigma 36.1% (realized 48.0%, book-implied 24.1%, realized weight 0.50), half-width 7.3c (width x1.00), fee x1; type crypto daily; `class:priceBinary|underlying:ETH|expiry:20270102-0600|targetPrice:1592.2|period:1d`
- **#96361 model:** perp 70.0755, sigma 66.4% (realized 62.2%, book-implied 70.6%, realized weight 0.50), half-width 7.9c (width x1.00), fee x2; type crypto binary; competition score 10 (0 bot/two-sided makers); `perp:HYPE|priceDescription:HYPE-USDC perp mark|seconds:60|threshold:72|time:20270101-2100`

## Competition filter (this run)

Not-held markets that passed the other filters, scored on public prints of the last 6h. Skip when the spread is under 2c or 2+ known-bot / two-sided-maker addresses traded.

| Market | Spread | Prints | Known bots | Two-sided makers | Score | Result |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| #96361 HYPE >= 72 at 01-01 21:00 UTC (out) | 19.8c | 4 | 0 | 0 | 10 | ok |
| #96346 BTC >= 50000 at 01-01 21:00 UTC (out) | 21.4c | 20 | 1 | 1 | 3.75 | ok |
| #96307 BTC >= 48500 at 01-01 21:00 UTC (fox 60s VWAP) | 4.0c | 6 | 0 | 0 | 2.665 | ok |
| #96905 SOL >= 59.853 at 01-02 06:00 UTC (daily) | 7.7c | 26 | 0 | 1 | 2.209 | ok |
| #96283 HYPE >= 72 at 01-01 21:00 UTC (fox 60s VWAP) | 2.1c | 4 | 0 | 1 | 0.561 | ok |
| #95529 BTC >= 50500 at 01-02 08:00 UTC (skew) | 18.1c | 0 | 0 | 0 | 0 | ok |
| #94859 xyz:SP500 >= 7315 at 01-06 21:00 UTC (skew) | 16.4c | 0 | 0 | 0 | 0 | ok |
| #94858 xyz:SP500 >= 7240 at 01-06 21:00 UTC (skew) | 13.6c | 0 | 0 | 0 | 0 | ok |
| #87798 xyz:CL >= 84 at 01-08 21:00 UTC (skew) | 9.9c | 0 | 0 | 0 | 0 | ok |
| #94856 xyz:XYZ100 >= 27440 at 01-06 21:00 UTC (skew) | 12.6c | 0 | 0 | 0 | 0 | ok |
| #91862 xyz:XYZ100 >= 27405 at 01-04 21:00 UTC (skew) | 13.1c | 0 | 0 | 0 | 0 | ok |
| #96360 HYPE >= 71 at 01-01 21:00 UTC (out) | 14.0c | 20 | 2 | 1 | 2.327 | competition: 2+ known-bot/two-sided makers |
| #96359 HYPE >= 70 at 01-01 21:00 UTC (out) | 6.1c | 20 | 1 | 2 | 1.018 | competition: 2+ known-bot/two-sided makers |
| #96344 BTC >= 49000 at 01-01 21:00 UTC (out) | 4.2c | 20 | 2 | 1 | 0.768 | competition: 2+ known-bot/two-sided makers |
| #96897 BTC >= 49148 at 01-02 06:00 UTC (daily) | 1.8c | 20 | 0 | 1 | 0.513 | competition: spread under 2c |

## Why markets were skipped (this run)

| Reason | Markets |
| :--- | ---: |
| type sports | 167 |
| 24h volume < $200 | 116 |
| type other | 41 |
| type touch | 30 |
| type range/scalar | 29 |
| same-day stock/index/commodity strike | 22 |
| under 6h to expiry | 9 |
| empty/one-sided book | 7 |
| spread over 30c | 1 |
| competition: spread under 2c | 2 |
| competition: 2+ known-bot/two-sided makers | 3 |
| US hours: NYSE holiday | 5 |

## Self-grading

- **Fills graded:** 22 of 22 fills (155 shares) have at least one timed markout; timed horizons ok 63, pending 0, missing 3. Markout = PnL per share vs our fill price, from our side, against the later book mid (share-weighted).

| Market type | Side | +10m | +30m | +60m | At settlement |
| :--- | :--- | ---: | ---: | ---: | ---: |
| crypto daily | ask (sold YES / bought NO) | -2.24c (n=3) | -4.46c (n=4) | -3.47c (n=4) | -44.61c (n=3) |
| crypto daily | bid (bought YES) | +0.97c (n=1) | -5.05c (n=2) | -9.19c (n=2) | -23.84c (n=2) |
| crypto daily (fox VWAP) | ask (sold YES / bought NO) | -8.69c (n=1) | -7.01c (n=1) | -10.33c (n=1) | -46.86c (n=1) |
| crypto daily (fox VWAP) | bid (bought YES) | -7.26c (n=3) | -9.56c (n=3) | -13.31c (n=3) | -10.32c (n=3) |
| stock/index binary | ask (sold YES / bought NO) | +0.74c (n=4) | -2.96c (n=4) | -3.37c (n=4) | +43.23c (n=4) |
| stock/index binary | bid (bought YES) | -3.44c (n=7) | -7.29c (n=8) | -7.74c (n=8) | -34.12c (n=8) |
| **all** |  | -2.40c (n=19) | -5.90c (n=22) | -6.84c (n=22) | -12.88c (n=21) |

- **Calibration:** 52 settled markets scored (model fair and book mid from our last snapshot before expiry); 25 priced markets not settled/scored yet. Lower is better.

| Market type | Settled | Model Brier | Book Brier | Model log loss | Book log loss | Avg hours before expiry |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| crypto binary | 13 | 0.0968 | 0.0810 | 0.3282 | 0.3120 | 10.7 |
| crypto daily | 10 | 0.1102 | 0.1059 | 0.3625 | 0.3582 | 10.0 |
| crypto daily (fox VWAP) | 27 | 0.0653 | 0.0741 | 0.2460 | 0.2787 | 4.6 |
| stock/index binary | 2 | 0.1623 | 0.1512 | 0.4926 | 0.4634 | 6.5 |
| **all** | 52 | 0.0855 | 0.0849 | 0.2985 | 0.3094 | |

- **Trend-tilt A/B test:** on. Group B moves S by 0.5 x the perp's last 30-min return (fair change capped at 3c); group A gets no tilt. Groups are fixed per market by a hash of the outcome id; fills and markets from before the test are not counted.

| Group | Fills (shares) | Avg +30m markout | Settled markets | Model Brier | Book Brier |
| :--- | ---: | ---: | ---: | ---: | ---: |
| A control | 5 (30) | -8.20c (n=5) | 20 | 0.1051 | 0.1034 |
| B trend tilt | 4 (16) | -3.54c (n=4) | 20 | 0.0494 | 0.0551 |

- **Auto-tuning:** on, gated. Width needs 30 graded fills per type (range 0.8-2, <= 0.1/day); vol blend needs 20 settlements per type (range 0.3-0.7, <= 0.05/day).

| Market type | Width x | Realized-vol weight | Graded fills (gate) | Avg +30m markout | Settlements (gate) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| crypto daily | 1.00 | 0.50 | 6/30 | -4.65c | 9/20 |
| crypto binary | 1.00 | 0.50 | 0/30 | n/a | 11/20 |
| stock/index binary | 1.00 | 0.50 | 12/30 | -5.67c | 2/20 |
| crypto daily (fox VWAP) | 1.00 | 0.60 | 4/30 | -8.87c | 27/20 |

Tuning changes (latest 10):
- 01-01 00:02 UTC crypto daily (fox VWAP) vol_w 0.55 -> 0.6: realized-vol fair Brier 0.0619 beats book-implied 0.0721 over 27 settlements: more realized
- 12-31 21:02 UTC crypto daily (fox VWAP) vol_w 0.5 -> 0.55: realized-vol fair Brier 0.0664 beats book-implied 0.0764 over 25 settlements: more realized

Today's runs: [2027-01-01.md](2027-01-01.md).
