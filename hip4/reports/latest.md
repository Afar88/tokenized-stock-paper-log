# HIP-4 paper market-maker: latest run

Run 4247 at 2027-01-01 07:12 UTC. **Paper only**: no wallet, no real orders.

- **Status:** OK
- **Markets worked:** 2 of max 8
- **Quotes resting:** 3 (2 new, 1 kept from earlier runs)
- **Fills this run:** none
- **Inventory:** #96901 8 NO @ 39.9c
- **Equity:** $10.54 vs $30.00 start ($-19.46); cash $7.86, inventory $2.68
- **PnL:** realized $-18.95 (after fees), unrealized $-0.51; fees paid $0.0178
- **Drawdown guard:** ok
- **Trading rules:** on; US regular session closed (NYSE holiday); next macro release NFP 2027-01-08 08:30 ET (crypto/index pause ±30/30 min); shock pauses: #96901 until 07:20 UTC (book spread 16.8c is 3.4x its recent median)
- **Headlines:** 1 checked, 0 flagged, pauses active: none
- **Notes:** #96901 shock breaker until 07:20 UTC (book spread 16.8c is 3.4x its recent median): closing quotes only

## Markets

| Market | State | Fair (band) | Book | Quotes | Position | Cost basis | Buying reserved | Inventory skew | Trend A/B |
| :--- | :--- | ---: | :--- | :--- | :--- | ---: | ---: | ---: | :--- |
| #96901 ETH >= 1592.2 at 01-02 06:00 UTC (daily) | reduce | 61.3c (57.3c-65.2c) | 58.1c / 74.9c | bid 8 @ 56.9c (reduce, kept) | 8 NO @ 39.9c | $3.19 | $0.00 | +2.14c (holding NO) | A control (perp -0.08%) |
| #96307 BTC >= 48500 at 01-01 21:00 UTC (fox 60s VWAP) | quote | 83.9c (74.3c-90.7c) | 81.0c / 85.1c | bid 4 @ 75.6c (open), ask 39 @ 92.2c (open) | flat | $0.00 | $6.07 | 0 | B tilt -0.13c (perp -0.02%) |

- **#96901 model:** perp 1601.15, sigma 36.9% (realized 48.5%, book-implied 25.4%, realized weight 0.50), half-width 6.7c (width x1.00), fee x1; type crypto daily; `class:priceBinary|underlying:ETH|expiry:20270102-0600|targetPrice:1592.2|period:1d`
- **#96307 model:** perp 49386.5, sigma 45.5% (realized 45.5%, book-implied n/a, realized weight 0.60), half-width 8.2c (width x1.00), fee x2; type crypto daily (fox VWAP); reference **proxy: HL BTC perp mid (Outfox index = 1s VWAP of these perp trades)**, recent-print VWAP gap -0.8 bp (73 prints), 60s averaging in the variance; competition score 2.73 (0 bot/two-sided makers); `perp:BTC|priceDescription:trade-second-vwap-v2 price grid https://outfox.trade/explorer/?perp=BTC|seconds:60|threshold:48500|time:20270101-2100`

## Competition filter (this run)

Not-held markets that passed the other filters, scored on public prints of the last 6h. Skip when the spread is under 2c or 2+ known-bot / two-sided-maker addresses traded.

| Market | Spread | Prints | Known bots | Two-sided makers | Score | Result |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| #96307 BTC >= 48500 at 01-01 21:00 UTC (fox 60s VWAP) | 4.1c | 6 | 0 | 0 | 2.73 | ok |
| #96283 HYPE >= 72 at 01-01 21:00 UTC (fox 60s VWAP) | 3.5c | 6 | 0 | 1 | 1.411 | ok |
| #95529 BTC >= 50500 at 01-02 08:00 UTC (skew) | 16.1c | 0 | 0 | 0 | 0 | ok |
| #94859 xyz:SP500 >= 7315 at 01-06 21:00 UTC (skew) | 16.1c | 0 | 0 | 0 | 0 | ok |
| #94858 xyz:SP500 >= 7240 at 01-06 21:00 UTC (skew) | 13.8c | 0 | 0 | 0 | 0 | ok |
| #87798 xyz:CL >= 84 at 01-08 21:00 UTC (skew) | 9.7c | 0 | 0 | 0 | 0 | ok |
| #94856 xyz:XYZ100 >= 27440 at 01-06 21:00 UTC (skew) | 12.6c | 0 | 0 | 0 | 0 | ok |
| #91862 xyz:XYZ100 >= 27405 at 01-04 21:00 UTC (skew) | 12.7c | 0 | 0 | 0 | 0 | ok |
| #96345 BTC >= 49500 at 01-01 21:00 UTC (out) | 28.8c | 20 | 1 | 2 | 3 | competition: 2+ known-bot/two-sided makers |
| #96359 HYPE >= 70 at 01-01 21:00 UTC (out) | 14.0c | 20 | 1 | 2 | 2.326 | competition: 2+ known-bot/two-sided makers |
| #96343 BTC >= 48500 at 01-01 21:00 UTC (out) | 4.2c | 16 | 2 | 0 | 1.208 | competition: 2+ known-bot/two-sided makers |
| #96897 BTC >= 49148 at 01-02 06:00 UTC (daily) | 1.8c | 20 | 0 | 0 | 1.193 | competition: spread under 2c |
| #96346 BTC >= 50000 at 01-01 21:00 UTC (out) | 4.9c | 20 | 2 | 1 | 0.972 | competition: 2+ known-bot/two-sided makers |
| #96344 BTC >= 49000 at 01-01 21:00 UTC (out) | 3.1c | 20 | 2 | 1 | 0.567 | competition: 2+ known-bot/two-sided makers |

## Why markets were skipped (this run)

| Reason | Markets |
| :--- | ---: |
| type sports | 167 |
| 24h volume < $200 | 112 |
| type other | 41 |
| type touch | 30 |
| type range/scalar | 29 |
| under 6h to expiry | 23 |
| same-day stock/index/commodity strike | 22 |
| empty/one-sided book | 7 |
| spread over 30c | 3 |
| competition: spread under 2c | 1 |
| competition: 2+ known-bot/two-sided makers | 5 |
| US hours: NYSE holiday | 5 |

## Self-grading

- **Fills graded:** 22 of 22 fills (155 shares) have at least one timed markout; timed horizons ok 62, pending 1, missing 3. Markout = PnL per share vs our fill price, from our side, against the later book mid (share-weighted).

| Market type | Side | +10m | +30m | +60m | At settlement |
| :--- | :--- | ---: | ---: | ---: | ---: |
| crypto daily | ask (sold YES / bought NO) | -2.24c (n=3) | -4.46c (n=4) | -3.24c (n=3) | -44.61c (n=3) |
| crypto daily | bid (bought YES) | +0.97c (n=1) | -5.05c (n=2) | -9.19c (n=2) | -23.84c (n=2) |
| crypto daily (fox VWAP) | ask (sold YES / bought NO) | -8.69c (n=1) | -7.01c (n=1) | -10.33c (n=1) | -46.86c (n=1) |
| crypto daily (fox VWAP) | bid (bought YES) | -7.26c (n=3) | -9.56c (n=3) | -13.31c (n=3) | -10.32c (n=3) |
| stock/index binary | ask (sold YES / bought NO) | +0.74c (n=4) | -2.96c (n=4) | -3.37c (n=4) | +43.23c (n=4) |
| stock/index binary | bid (bought YES) | -3.44c (n=7) | -7.29c (n=8) | -7.74c (n=8) | -34.12c (n=8) |
| **all** |  | -2.40c (n=19) | -5.90c (n=22) | -7.00c (n=21) | -12.88c (n=21) |

- **Calibration:** 51 settled markets scored (model fair and book mid from our last snapshot before expiry); 24 priced markets not settled/scored yet. Lower is better.

| Market type | Settled | Model Brier | Book Brier | Model log loss | Book log loss | Avg hours before expiry |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| crypto binary | 12 | 0.1039 | 0.0864 | 0.3461 | 0.3266 | 11.0 |
| crypto daily | 10 | 0.1102 | 0.1059 | 0.3625 | 0.3582 | 10.0 |
| crypto daily (fox VWAP) | 27 | 0.0653 | 0.0741 | 0.2460 | 0.2787 | 4.6 |
| stock/index binary | 2 | 0.1623 | 0.1512 | 0.4926 | 0.4634 | 6.5 |
| **all** | 51 | 0.0870 | 0.0863 | 0.3021 | 0.3128 | |

- **Trend-tilt A/B test:** on. Group B moves S by 0.5 x the perp's last 30-min return (fair change capped at 3c); group A gets no tilt. Groups are fixed per market by a hash of the outcome id; fills and markets from before the test are not counted.

| Group | Fills (shares) | Avg +30m markout | Settled markets | Model Brier | Book Brier |
| :--- | ---: | ---: | ---: | ---: | ---: |
| A control | 5 (30) | -8.20c (n=5) | 19 | 0.1100 | 0.1080 |
| B trend tilt | 4 (16) | -3.54c (n=4) | 20 | 0.0494 | 0.0551 |

- **Auto-tuning:** on, gated. Width needs 30 graded fills per type (range 0.8-2, <= 0.1/day); vol blend needs 20 settlements per type (range 0.3-0.7, <= 0.05/day).

| Market type | Width x | Realized-vol weight | Graded fills (gate) | Avg +30m markout | Settlements (gate) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| crypto daily | 1.00 | 0.50 | 6/30 | -4.65c | 9/20 |
| crypto binary | 1.00 | 0.50 | 0/30 | n/a | 10/20 |
| stock/index binary | 1.00 | 0.50 | 12/30 | -5.67c | 2/20 |
| crypto daily (fox VWAP) | 1.00 | 0.60 | 4/30 | -8.87c | 27/20 |

Tuning changes (latest 10):
- 01-01 00:02 UTC crypto daily (fox VWAP) vol_w 0.55 -> 0.6: realized-vol fair Brier 0.0619 beats book-implied 0.0721 over 27 settlements: more realized
- 12-31 21:02 UTC crypto daily (fox VWAP) vol_w 0.5 -> 0.55: realized-vol fair Brier 0.0664 beats book-implied 0.0764 over 25 settlements: more realized

Today's runs: [2027-01-01.md](2027-01-01.md).
