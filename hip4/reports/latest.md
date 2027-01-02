# HIP-4 paper market-maker: latest run

Run 5127 at 2027-01-02 13:13 UTC. **Paper only**: no wallet, no real orders.

- **Status:** OK
- **Markets worked:** 4 of max 8
- **Quotes resting:** 6 (1 new, 5 kept from earlier runs)
- **Fills this run:** none
- **Inventory:** #98369 8 NO @ 42.5c; #98373 9 NO @ 35.7c
- **Equity:** $17.47 vs $30.00 start ($-12.53); cash $9.23, inventory $8.24
- **PnL:** realized $-14.15 (after fees), unrealized $+1.62; fees paid $0.0234
- **Drawdown guard:** ok
- **Trading rules:** on; US regular session closed (weekend); next macro release NFP 2027-01-08 08:30 ET (crypto/index pause ±30/30 min); shock pauses: none
- **Headlines:** 2 checked, 0 flagged, pauses active: BTC until 13:38 UTC
- **Notes:** #97792 headline tripwire: opening quotes paused until 2027-01-02 13:38 UTC; `Bitcoin Sinks to $47,000 as U.S. Unleashes Fresh Attacks on Iran - Eurasia Business News — The headline reports a major geopolitical escalation involving U.S. strikes on Iran, which is a fresh macro shock driving risk-off sentiment and a sharp drop in Bitcoin.`

## Markets

| Market | State | Fair (band) | Book | Quotes | Position | Cost basis | Buying reserved | Inventory skew | Trend A/B |
| :--- | :--- | ---: | :--- | :--- | :--- | ---: | ---: | ---: | :--- |
| #98369 ETH >= 1525.7 at 01-03 06:00 UTC (daily) | reduce | 50.1c (49.9c-50.2c) | 47.9c / 54.2c | bid 8 @ 48.1c (reduce, kept) | 8 NO @ 42.5c | $3.40 | $0.00 | +0.86c (holding NO) | B tilt +0.63c (perp +0.07%) |
| #98373 SOL >= 57.39 at 01-03 06:00 UTC (daily) | reduce | 51.6c (50.7c-52.3c) | 49.3c / 54.7c | bid 9 @ 49.4c (reduce, kept) | 9 NO @ 35.7c | $3.22 | $0.00 | +0.69c (holding NO) | A control (perp +0.12%) |
| #97784 ETH >= 1520 at 01-02 21:00 UTC (fox 60s VWAP) | quote | 60.5c (57.1c-63.8c) | 57.4c / 61.7c | bid 6 @ 57.1c (open, kept), ask 9 @ 63.9c (open, kept) | flat | $0.00 | $6.67 | 0 | B tilt +0.90c (perp +0.07%) |
| #97794 HYPE >= 69 at 01-02 21:00 UTC (fox 60s VWAP) | quote | 20.6c (13.8c-29.2c) | 18.3c / 21.0c | ask 2 @ 27.9c (open, kept), bid 8 @ 12.9c (open) | flat | $0.00 | $2.47 | 0 | B tilt +1.12c (perp +0.16%) |

- **#98369 model:** perp 1525.65, sigma 49.8% (realized 49.8%, book-implied n/a, realized weight 0.50), half-width 2.5c (width x1.00), fee x1; type crypto daily; `class:priceBinary|underlying:ETH|expiry:20270103-0600|targetPrice:1525.7|period:1d`
- **#98373 model:** perp 57.4505, sigma 48.5% (realized 56.6%, book-implied 40.5%, realized weight 0.50), half-width 2.1c (width x1.00), fee x1; type crypto daily; `class:priceBinary|underlying:SOL|expiry:20270103-0600|targetPrice:57.39|period:1d`
- **#97784 model:** perp 1525.65, sigma 49.8% (realized 49.8%, book-implied n/a, realized weight 0.60), half-width 3.3c (width x1.00), fee x2; type crypto daily (fox VWAP); reference **proxy: HL ETH perp mid (Outfox index = 1s VWAP of these perp trades)**, recent-print VWAP gap -1.4 bp (33 prints), 60s averaging in the variance; competition score 1.158 (1 bot/two-sided makers); `perp:ETH|priceDescription:trade-second-vwap-v2 price grid https://outfox.trade/explorer/?perp=ETH|seconds:60|threshold:1520|time:20270102-2100`
- **#97794 model:** perp 67.8215, sigma 68.1% (realized 67.9%, book-implied 68.5%, realized weight 0.60), half-width 7.7c (width x1.00), fee x2; type crypto daily (fox VWAP); reference **proxy: HL HYPE perp mid (Outfox index = 1s VWAP of these perp trades)**, recent-print VWAP gap -1.6 bp (47 prints), 60s averaging in the variance; competition score 1.114 (1 bot/two-sided makers); `perp:HYPE|priceDescription:trade-second-vwap-v2 price grid https://outfox.trade/explorer/?perp=HYPE|seconds:60|threshold:69|time:20270102-2100`

## Competition filter (this run)

Not-held markets that passed the other filters, scored on public prints of the last 6h. Skip when the spread is under 2c or 2+ known-bot / two-sided-maker addresses traded.

| Market | Spread | Prints | Known bots | Two-sided makers | Score | Result |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| #98513 BTC >= 47500 at 01-03 08:00 UTC (skew) | 11.3c | 18 | 0 | 0 | 7.533 | ok |
| #98512 BTC >= 46000 at 01-03 08:00 UTC (skew) | 10.6c | 14 | 1 | 0 | 5.3 | ok |
| #87788 xyz:ANT >= 155 at 01-08 21:00 UTC (skew) | 15.3c | 2 | 0 | 0 | 5 | ok |
| #98515 BTC >= 48000 at 01-03 08:00 UTC (skew) | 10.6c | 14 | 0 | 0 | 3.533 | ok |
| #97792 BTC >= 47000 at 01-02 21:00 UTC (fox 60s VWAP) | 4.2c | 4 | 0 | 0 | 2.785 | ok |
| #97784 ETH >= 1520 at 01-02 21:00 UTC (fox 60s VWAP) | 4.3c | 6 | 0 | 1 | 1.158 | ok |
| #97789 BTC >= 47500 at 01-02 21:00 UTC (fox 60s VWAP) | 2.9c | 20 | 0 | 1 | 1.152 | ok |
| #97794 HYPE >= 69 at 01-02 21:00 UTC (fox 60s VWAP) | 2.8c | 16 | 0 | 1 | 1.114 | ok |
| #97796 HYPE >= 68 at 01-02 21:00 UTC (fox 60s VWAP) | 3.5c | 8 | 0 | 1 | 0.78 | ok |
| #98366 BTC >= 46853 at 01-03 06:00 UTC (daily) | 2.0c | 20 | 0 | 1 | 0.451 | ok |
| #97835 BTC >= 47000 at 01-02 21:00 UTC (out) | 6.2c | 20 | 1 | 2 | 1.128 | competition: 2+ known-bot/two-sided makers |
| #97832 BTC >= 47500 at 01-02 21:00 UTC (out) | 0.4c | 20 | 2 | 2 | 0.059 | competition: spread under 2c |

## Why markets were skipped (this run)

| Reason | Markets |
| :--- | ---: |
| type sports | 224 |
| 24h volume < $200 | 121 |
| type other | 51 |
| type touch | 34 |
| type range/scalar | 29 |
| same-day stock/index/commodity strike | 22 |
| empty/one-sided book | 16 |
| under 6h to expiry | 9 |
| spread over 30c | 2 |
| competition: spread under 2c | 1 |
| competition: 2+ known-bot/two-sided makers | 1 |
| US hours: weekend | 1 |
| headline tripwire | 1 |

## Self-grading

- **Fills graded:** 24 of 24 fills (172 shares) have at least one timed markout; timed horizons ok 68, pending 1, missing 3. Markout = PnL per share vs our fill price, from our side, against the later book mid (share-weighted).

| Market type | Side | +10m | +30m | +60m | At settlement |
| :--- | :--- | ---: | ---: | ---: | ---: |
| crypto daily | ask (sold YES / bought NO) | +1.97c (n=5) | +0.64c (n=6) | +0.38c (n=5) | -8.18c (n=4) |
| crypto daily | bid (bought YES) | +0.97c (n=1) | -5.05c (n=2) | -9.19c (n=2) | -23.84c (n=2) |
| crypto daily (fox VWAP) | ask (sold YES / bought NO) | -8.69c (n=1) | -7.01c (n=1) | -10.33c (n=1) | -46.86c (n=1) |
| crypto daily (fox VWAP) | bid (bought YES) | -7.26c (n=3) | -9.56c (n=3) | -13.31c (n=3) | -10.32c (n=3) |
| stock/index binary | ask (sold YES / bought NO) | +0.74c (n=4) | -2.96c (n=4) | -3.37c (n=4) | +43.23c (n=4) |
| stock/index binary | bid (bought YES) | -3.44c (n=7) | -7.29c (n=8) | -7.74c (n=8) | -34.12c (n=8) |
| **all** |  | -1.25c (n=21) | -4.57c (n=24) | -5.91c (n=23) | -9.11c (n=22) |

- **Calibration:** 76 settled markets scored (model fair and book mid from our last snapshot before expiry); 28 priced markets not settled/scored yet. Lower is better.

| Market type | Settled | Model Brier | Book Brier | Model log loss | Book log loss | Avg hours before expiry |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| crypto binary | 23 | 0.1546 | 0.1477 | 0.4711 | 0.4687 | 12.5 |
| crypto daily | 13 | 0.2128 | 0.2158 | 0.5994 | 0.6099 | 12.1 |
| crypto daily (fox VWAP) | 38 | 0.0909 | 0.1095 | 0.3079 | 0.3626 | 6.3 |
| stock/index binary | 2 | 0.1623 | 0.1512 | 0.4926 | 0.4634 | 6.5 |
| **all** | 76 | 0.1329 | 0.1403 | 0.4120 | 0.4397 | |

- **Trend-tilt A/B test:** on. Group B moves S by 0.5 x the perp's last 30-min return (fair change capped at 3c); group A gets no tilt. Groups are fixed per market by a hash of the outcome id; fills and markets from before the test are not counted.

| Group | Fills (shares) | Avg +30m markout | Settled markets | Model Brier | Book Brier |
| :--- | ---: | ---: | ---: | ---: | ---: |
| A control | 6 (39) | -4.52c (n=6) | 33 | 0.1645 | 0.1748 |
| B trend tilt | 5 (24) | +0.08c (n=5) | 31 | 0.1070 | 0.1177 |

- **Auto-tuning:** on, gated. Width needs 30 graded fills per type (range 0.8-2, <= 0.1/day); vol blend needs 20 settlements per type (range 0.3-0.7, <= 0.05/day).

| Market type | Width x | Realized-vol weight | Graded fills (gate) | Avg +30m markout | Settlements (gate) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| crypto daily | 1.00 | 0.50 | 8/30 | -0.58c | 12/20 |
| crypto binary | 1.00 | 0.60 | 0/30 | n/a | 21/20 |
| stock/index binary | 1.00 | 0.50 | 12/30 | -5.67c | 2/20 |
| crypto daily (fox VWAP) | 1.00 | 0.60 | 4/30 | -8.87c | 38/20 |

Tuning changes (latest 10):
- 01-02 00:03 UTC crypto binary vol_w 0.55 -> 0.6: realized-vol fair Brier 0.1455 beats book-implied 0.1652 over 20 settlements: more realized
- 01-01 21:18 UTC crypto binary vol_w 0.5 -> 0.55: realized-vol fair Brier 0.1455 beats book-implied 0.1652 over 20 settlements: more realized
- 01-01 00:02 UTC crypto daily (fox VWAP) vol_w 0.55 -> 0.6: realized-vol fair Brier 0.0619 beats book-implied 0.0721 over 27 settlements: more realized
- 12-31 21:02 UTC crypto daily (fox VWAP) vol_w 0.5 -> 0.55: realized-vol fair Brier 0.0664 beats book-implied 0.0764 over 25 settlements: more realized

Today's runs: [2027-01-02.md](2027-01-02.md).
