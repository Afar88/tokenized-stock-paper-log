# HIP-4 paper market-maker: latest run

Run 5286 at 2027-01-02 14:13 UTC. **Paper only**: no wallet, no real orders.

- **Status:** OK
- **Markets worked:** 5 of max 8
- **Quotes resting:** 7 (4 new, 3 kept from earlier runs)
- **Fills this run:** none
- **Inventory:** #97784 7 YES @ 44.4c; #98369 8 NO @ 42.5c; #98373 9 NO @ 35.7c
- **Equity:** $19.28 vs $30.00 start ($-10.72); cash $6.12, inventory $13.16
- **PnL:** realized $-14.15 (after fees), unrealized $+3.43; fees paid $0.0234
- **Drawdown guard:** ok
- **Trading rules:** on; US regular session closed (weekend); next macro release NFP 2027-01-08 08:30 ET (crypto/index pause ±30/30 min); shock pauses: #98369 until 14:38 UTC (book spread 29.4c is 5.4x its recent median); #97796 until 14:38 UTC (book spread 24.6c is 6.4x its recent median); #97784 until 14:39 UTC (ETH perp moved 2.12% in 10 min (> 1%)); #98373 until 14:39 UTC (SOL perp moved 1.26% in 10 min (> 1%)); #97787 until 14:43 UTC (ETH perp moved 2.13% in 10 min (> 1%))
- **Exit guard:** #97784 exit guard: held ask at 53.3c (wanted 38.9c; shock breaker pause); #98369 exit guard: held bid at 1.1c (wanted 28.7c; shock breaker pause); #98373 exit guard: held bid at 26.7c (wanted 34.7c; shock breaker pause)
- **Headlines:** 3 checked, 0 flagged, pauses active: none
- **Notes:** #97784 shock breaker until 14:39 UTC (ETH perp moved 2.12% in 10 min (> 1%)): closing quotes only; #98369 shock breaker until 14:38 UTC (book spread 29.4c is 5.4x its recent median): closing quotes only; #98373 shock breaker until 14:39 UTC (SOL perp moved 1.26% in 10 min (> 1%)): closing quotes only; #97784 exit guard: held ask at 53.3c (wanted 38.9c; shock breaker pause); #98369 exit guard: held bid at 1.1c (wanted 28.7c; shock breaker pause); #98373 exit guard: held bid at 26.7c (wanted 34.7c; shock breaker pause)

## Markets

| Market | State | Fair (band) | Book | Quotes | Position | Cost basis | Buying reserved | Inventory skew | Trend A/B |
| :--- | :--- | ---: | :--- | :--- | :--- | ---: | ---: | ---: | :--- |
| #97784 ETH >= 1520 at 01-02 21:00 UTC (fox 60s VWAP) | reduce | 31.6c (27.0c-36.3c) | 35.0c / 39.0c | ask 7 @ 53.3c (reduce, kept) | 7 YES @ 44.4c | $3.11 | $0.00 | -1.44c (holding YES) | B tilt -3.00c (perp -1.33%) |
| #98369 ETH >= 1525.7 at 01-03 06:00 UTC (daily) | reduce | 31.7c (27.3c-36.2c) | 34.7c / 39.8c | bid 8 @ 1.1c (reduce, kept) | 8 NO @ 42.5c | $3.40 | $0.00 | +1.52c (holding NO) | B tilt -3.00c (perp -1.33%) |
| #98373 SOL >= 57.39 at 01-03 06:00 UTC (daily) | reduce | 39.6c (36.5c-42.7c) | 34.6c / 42.1c | bid 9 @ 26.7c (reduce, kept) | 9 NO @ 35.7c | $3.22 | $0.00 | +0.99c (holding NO) | A control (perp -1.04%) |
| #98512 BTC >= 46000 at 01-03 08:00 UTC (skew) | quote | 73.6c (65.2c-80.5c) | 71.1c / 80.0c | bid 2 @ 65.9c (open), ask 6 @ 81.2c (open) | flat | $0.00 | $2.45 | 0 | B tilt -3.00c (perp -0.79%) |
| #98515 BTC >= 48000 at 01-03 08:00 UTC (skew) | quote | 10.0c (4.4c-19.4c) | 9.1c / 18.0c | bid 40 @ 2.5c (open), ask 2 @ 17.9c (open) | flat | $0.00 | $2.64 | 0 | A control (perp -0.79%) |

- **#97784 model:** perp 1509.85, sigma 62.0% (realized 50.3%, book-implied 79.7%, realized weight 0.60), half-width 4.6c (width x1.00), fee x2; type crypto daily (fox VWAP); reference **proxy: HL ETH perp mid (Outfox index = 1s VWAP of these perp trades)**, recent-print VWAP gap +0.5 bp (129 prints), 60s averaging in the variance; `perp:ETH|priceDescription:trade-second-vwap-v2 price grid https://outfox.trade/explorer/?perp=ETH|seconds:60|threshold:1520|time:20270102-2100`
- **#98369 model:** perp 1509.85, sigma 65.0% (realized 50.3%, book-implied 79.7%, realized weight 0.50), half-width 4.5c (width x1.00), fee x1; type crypto daily; `class:priceBinary|underlying:ETH|expiry:20270103-0600|targetPrice:1525.7|period:1d`
- **#98373 model:** perp 57.0775, sigma 50.9% (realized 56.7%, book-implied 45.0%, realized weight 0.50), half-width 3.1c (width x1.00), fee x1; type crypto daily; `class:priceBinary|underlying:SOL|expiry:20270103-0600|targetPrice:57.39|period:1d`
- **#98512 model:** perp 46723.5, sigma 47.1% (realized 47.1%, book-implied n/a, realized weight 0.60), half-width 7.6c (width x1.00), fee x2; type crypto binary; competition score 4.45 (1 bot/two-sided makers); `perp:BTC|priceDescription:the Hyperliquid BTC perp trade|seconds:90|threshold:46000|time:20270103-0800`
- **#98515 model:** perp 46723.5, sigma 47.1% (realized 47.1%, book-implied n/a, realized weight 0.60), half-width 7.5c (width x1.00), fee x2; type crypto binary; competition score 2.967 (0 bot/two-sided makers); `perp:BTC|priceDescription:the Hyperliquid BTC perp trade|seconds:90|threshold:48000|time:20270103-0800`

## Competition filter (this run)

Not-held markets that passed the other filters, scored on public prints of the last 6h. Skip when the spread is under 2c or 2+ known-bot / two-sided-maker addresses traded.

| Market | Spread | Prints | Known bots | Two-sided makers | Score | Result |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| #87788 xyz:ANT >= 155 at 01-08 21:00 UTC (skew) | 15.5c | 2 | 0 | 0 | 5 | ok |
| #98512 BTC >= 46000 at 01-03 08:00 UTC (skew) | 8.9c | 14 | 1 | 0 | 4.45 | ok |
| #97787 ETH >= 1480 at 01-02 21:00 UTC (fox 60s VWAP) | 3.7c | 10 | 0 | 0 | 3.733 | ok |
| #98513 BTC >= 47500 at 01-03 08:00 UTC (skew) | 9.4c | 16 | 0 | 0 | 3.133 | ok |
| #98515 BTC >= 48000 at 01-03 08:00 UTC (skew) | 8.9c | 14 | 0 | 0 | 2.967 | ok |
| #97835 BTC >= 47000 at 01-02 21:00 UTC (out) | 12.3c | 20 | 1 | 1 | 2.733 | ok |
| #97789 BTC >= 47500 at 01-02 21:00 UTC (fox 60s VWAP) | 4.4c | 20 | 0 | 1 | 1.754 | ok |
| #97796 HYPE >= 68 at 01-02 21:00 UTC (fox 60s VWAP) | 3.3c | 10 | 0 | 1 | 1.323 | ok |
| #97794 HYPE >= 69 at 01-02 21:00 UTC (fox 60s VWAP) | 3.2c | 12 | 0 | 1 | 1.07 | ok |
| #97793 BTC >= 46500 at 01-02 21:00 UTC (fox 60s VWAP) | 3.3c | 20 | 0 | 1 | 0.955 | ok |
| #97792 BTC >= 47000 at 01-02 21:00 UTC (fox 60s VWAP) | 2.2c | 20 | 0 | 1 | 0.744 | ok |
| #97832 BTC >= 47500 at 01-02 21:00 UTC (out) | 2.1c | 20 | 1 | 1 | 0.532 | ok |
| #98366 BTC >= 46853 at 01-03 06:00 UTC (daily) | 0.5c | 20 | 0 | 0 | 0.518 | competition: spread under 2c |

## Why markets were skipped (this run)

| Reason | Markets |
| :--- | ---: |
| type sports | 224 |
| 24h volume < $200 | 118 |
| type other | 51 |
| type touch | 34 |
| type range/scalar | 29 |
| same-day stock/index/commodity strike | 22 |
| empty/one-sided book | 19 |
| under 6h to expiry | 9 |
| spread over 30c | 3 |
| competition: spread under 2c | 1 |
| US hours: weekend | 1 |
| shock breaker: tripped | 1 |
| shock breaker: pause | 1 |

## Self-grading

- **Fills graded:** 24 of 25 fills (179 shares) have at least one timed markout; timed horizons ok 69, pending 3, missing 3. Markout = PnL per share vs our fill price, from our side, against the later book mid (share-weighted).

| Market type | Side | +10m | +30m | +60m | At settlement |
| :--- | :--- | ---: | ---: | ---: | ---: |
| crypto daily | ask (sold YES / bought NO) | +1.97c (n=5) | +0.64c (n=6) | +0.82c (n=6) | -8.18c (n=4) |
| crypto daily | bid (bought YES) | +0.97c (n=1) | -5.05c (n=2) | -9.19c (n=2) | -23.84c (n=2) |
| crypto daily (fox VWAP) | ask (sold YES / bought NO) | -8.69c (n=1) | -7.01c (n=1) | -10.33c (n=1) | -46.86c (n=1) |
| crypto daily (fox VWAP) | bid (bought YES) | -7.26c (n=3) | -9.56c (n=3) | -13.31c (n=3) | -10.32c (n=3) |
| stock/index binary | ask (sold YES / bought NO) | +0.74c (n=4) | -2.96c (n=4) | -3.37c (n=4) | +43.23c (n=4) |
| stock/index binary | bid (bought YES) | -3.44c (n=7) | -7.29c (n=8) | -7.74c (n=8) | -34.12c (n=8) |
| **all** |  | -1.25c (n=21) | -4.57c (n=24) | -5.51c (n=24) | -9.11c (n=22) |

- **Calibration:** 76 settled markets scored (model fair and book mid from our last snapshot before expiry); 30 priced markets not settled/scored yet. Lower is better.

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
| B trend tilt | 6 (31) | +0.08c (n=5) | 31 | 0.1070 | 0.1177 |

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
