# HIP-4 paper market-maker: latest run

Run 4123 at 2027-01-01 05:12 UTC. **Paper only**: no wallet, no real orders.

- **Status:** OK
- **Markets worked:** 2 of max 8
- **Quotes resting:** 4 (0 new, 4 kept from earlier runs)
- **Fills this run:** none
- **Inventory:** flat
- **Equity:** $11.05 vs $30.00 start ($-18.95); cash $11.05, inventory $0.00
- **PnL:** realized $-18.95 (after fees), unrealized $+0.00; fees paid $0.0178
- **Drawdown guard:** ok
- **Trading rules:** on; US regular session closed (NYSE holiday); next macro release NFP 2027-01-08 08:30 ET (crypto/index pause ±30/30 min); shock pauses: none
- **Headlines:** 1 checked, 0 flagged, pauses active: none

## Markets

| Market | State | Fair (band) | Book | Quotes | Position | Cost basis | Buying reserved | Inventory skew | Trend A/B |
| :--- | :--- | ---: | :--- | :--- | :--- | ---: | ---: | ---: | :--- |
| #96307 BTC >= 48500 at 01-01 21:00 UTC (fox 60s VWAP) | quote | 80.2c (71.4c-87.1c) | 73.8c / 78.1c | bid 2 @ 72.6c (open, kept), ask 9 @ 88.5c (open, kept) | flat | $0.00 | $2.49 | 0 | B tilt +1.34c (perp +0.17%) |
| #96299 ETH >= 1560 at 01-01 21:00 UTC (fox 60s VWAP) | quote | 85.0c (75.4c-91.9c) | 79.1c / 84.1c | bid 4 @ 76.4c (open, kept), ask 43 @ 92.9c (open, kept) | flat | $0.00 | $6.11 | 0 | B tilt +1.68c (perp +0.30%) |

- **#96307 model:** perp 49192.5, sigma 41.3% (realized 45.4%, book-implied 35.2%, realized weight 0.60), half-width 7.9c (width x1.00), fee x2; type crypto daily (fox VWAP); reference **proxy: HL BTC perp mid (Outfox index = 1s VWAP of these perp trades)**, recent-print VWAP gap +0.8 bp (184 prints), 60s averaging in the variance; competition score 4.297 (0 bot/two-sided makers); `perp:BTC|priceDescription:trade-second-vwap-v2 price grid https://outfox.trade/explorer/?perp=BTC|seconds:60|threshold:48500|time:20270101-2100`
- **#96299 model:** perp 1593.15, sigma 50.7% (realized 48.3%, book-implied 54.3%, realized weight 0.60), half-width 8.2c (width x1.00), fee x2; type crypto daily (fox VWAP); reference **proxy: HL ETH perp mid (Outfox index = 1s VWAP of these perp trades)**, recent-print VWAP gap -0.5 bp (128 prints), 60s averaging in the variance; competition score 1.636 (0 bot/two-sided makers); `perp:ETH|priceDescription:trade-second-vwap-v2 price grid https://outfox.trade/explorer/?perp=ETH|seconds:60|threshold:1560|time:20270101-2100`

## Competition filter (this run)

Not-held markets that passed the other filters, scored on public prints of the last 6h. Skip when the spread is under 2c or 2+ known-bot / two-sided-maker addresses traded.

| Market | Spread | Prints | Known bots | Two-sided makers | Score | Result |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| #96307 BTC >= 48500 at 01-01 21:00 UTC (fox 60s VWAP) | 4.3c | 8 | 0 | 0 | 4.297 | ok |
| #96299 ETH >= 1560 at 01-01 21:00 UTC (fox 60s VWAP) | 4.9c | 4 | 0 | 0 | 1.636 | ok |
| #94859 xyz:SP500 >= 7315 at 01-06 21:00 UTC (skew) | 16.5c | 0 | 0 | 0 | 0 | ok |
| #94858 xyz:SP500 >= 7240 at 01-06 21:00 UTC (skew) | 13.9c | 0 | 0 | 0 | 0 | ok |
| #87798 xyz:CL >= 84 at 01-08 21:00 UTC (skew) | 6.6c | 0 | 0 | 0 | 0 | ok |
| #94856 xyz:XYZ100 >= 27440 at 01-06 21:00 UTC (skew) | 12.3c | 0 | 0 | 0 | 0 | ok |
| #91862 xyz:XYZ100 >= 27405 at 01-04 21:00 UTC (skew) | 12.6c | 0 | 0 | 0 | 0 | ok |
| #96343 BTC >= 48500 at 01-01 21:00 UTC (out) | 5.8c | 20 | 2 | 0 | 1.657 | competition: 2+ known-bot/two-sided makers |
| #96359 HYPE >= 70 at 01-01 21:00 UTC (out) | 4.4c | 20 | 1 | 2 | 0.679 | competition: 2+ known-bot/two-sided makers |
| #96360 HYPE >= 71 at 01-01 21:00 UTC (out) | 1.7c | 20 | 1 | 2 | 0.283 | competition: spread under 2c |
| #96344 BTC >= 49000 at 01-01 21:00 UTC (out) | 0.9c | 20 | 2 | 0 | 0.201 | competition: spread under 2c |

## Why markets were skipped (this run)

| Reason | Markets |
| :--- | ---: |
| type sports | 170 |
| 24h volume < $200 | 111 |
| type other | 41 |
| type touch | 30 |
| type range/scalar | 29 |
| under 6h to expiry | 28 |
| same-day stock/index/commodity strike | 21 |
| empty/one-sided book | 10 |
| spread over 30c | 2 |
| competition: spread under 2c | 2 |
| competition: 2+ known-bot/two-sided makers | 2 |
| US hours: NYSE holiday | 5 |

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

- **Calibration:** 48 settled markets scored (model fair and book mid from our last snapshot before expiry); 23 priced markets not settled/scored yet. Lower is better.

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
| crypto daily (fox VWAP) | 1.00 | 0.60 | 4/30 | -8.87c | 27/20 |

Tuning changes (latest 10):
- 01-01 00:02 UTC crypto daily (fox VWAP) vol_w 0.55 -> 0.6: realized-vol fair Brier 0.0619 beats book-implied 0.0721 over 27 settlements: more realized
- 12-31 21:02 UTC crypto daily (fox VWAP) vol_w 0.5 -> 0.55: realized-vol fair Brier 0.0664 beats book-implied 0.0764 over 25 settlements: more realized

Today's runs: [2027-01-01.md](2027-01-01.md).
