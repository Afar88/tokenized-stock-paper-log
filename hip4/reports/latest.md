# HIP-4 paper market-maker: latest run

Run 5444 at 2027-01-02 15:13 UTC. **Paper only**: no wallet, no real orders.

- **Status:** OK
- **Markets worked:** 5 of max 8
- **Quotes resting:** 7 (4 new, 3 kept from earlier runs)
- **Fills this run:** none
- **Inventory:** #97784 7 YES @ 44.4c; #98369 8 NO @ 42.5c; #98373 9 NO @ 35.7c
- **Equity:** $19.51 vs $30.00 start ($-10.49); cash $6.12, inventory $13.39
- **PnL:** realized $-14.15 (after fees), unrealized $+3.66; fees paid $0.0234
- **Drawdown guard:** ok
- **Trading rules:** on; US regular session closed (weekend); next macro release NFP 2027-01-08 08:30 ET (crypto/index pause ±30/30 min); shock pauses: none
- **Exit guard:** #97784 exit guard: step-limited ask to 38.3c (wanted 26.1c; previous 41.3c, max step); #98369 exit guard: step-limited bid to 16.1c (wanted 18.6c; previous 13.1c, max step)
- **Headlines:** 2 checked, 0 flagged, pauses active: none
- **Notes:** #97784 exit guard: step-limited ask to 38.3c (wanted 26.1c; previous 41.3c, max step); #98369 exit guard: step-limited bid to 16.1c (wanted 18.6c; previous 13.1c, max step)

## Markets

| Market | State | Fair (band) | Book | Quotes | Position | Cost basis | Buying reserved | Inventory skew | Trend A/B |
| :--- | :--- | ---: | :--- | :--- | :--- | ---: | ---: | ---: | :--- |
| #97784 ETH >= 1520 at 01-02 21:00 UTC (fox 60s VWAP) | reduce | 17.9c (11.1c-26.3c) | 23.4c / 26.2c | ask 7 @ 38.3c (reduce, kept) | 7 YES @ 44.4c | $3.11 | $0.00 | -2.35c (holding YES) | B tilt -3.00c (perp -0.72%) |
| #98369 ETH >= 1525.7 at 01-03 06:00 UTC (daily) | reduce | 23.0c (16.8c-30.1c) | 26.5c / 32.0c | bid 8 @ 16.1c (reduce, kept) | 8 NO @ 42.5c | $3.40 | $0.00 | +2.25c (holding NO) | B tilt -3.00c (perp -0.72%) |
| #98373 SOL >= 57.39 at 01-03 06:00 UTC (daily) | reduce | 35.0c (30.6c-39.5c) | 27.5c / 39.4c | bid 9 @ 27.6c (reduce, kept) | 9 NO @ 35.7c | $3.22 | $0.00 | +1.52c (holding NO) | A control (perp -0.48%) |
| #98513 BTC >= 47500 at 01-03 08:00 UTC (skew) | quote | 21.0c (14.2c-29.2c) | 19.1c / 30.4c | bid 8 @ 13.4c (open), ask 2 @ 30.3c (open) | flat | $0.00 | $2.47 | 0 | A control (perp -0.36%) |
| #98512 BTC >= 46000 at 01-03 08:00 UTC (skew) | quote | 72.4c (64.4c-79.2c) | 69.6c / 80.0c | bid 2 @ 65.0c (open), ask 5 @ 79.9c (open) | flat | $0.00 | $2.30 | 0 | B tilt -2.71c (perp -0.36%) |

- **#97784 model:** perp 1501.45, sigma 59.7% (realized 50.5%, book-implied 73.5%, realized weight 0.60), half-width 7.6c (width x1.00), fee x2; type crypto daily (fox VWAP); reference **proxy: HL ETH perp mid (Outfox index = 1s VWAP of these perp trades)**, recent-print VWAP gap -2.1 bp (190 prints), 60s averaging in the variance; `perp:ETH|priceDescription:trade-second-vwap-v2 price grid https://outfox.trade/explorer/?perp=ETH|seconds:60|threshold:1520|time:20270102-2100`
- **#98369 model:** perp 1501.45, sigma 62.0% (realized 50.5%, book-implied 73.5%, realized weight 0.50), half-width 6.6c (width x1.00), fee x1; type crypto daily; `class:priceBinary|underlying:ETH|expiry:20270103-0600|targetPrice:1525.7|period:1d`
- **#98373 model:** perp 56.9395, sigma 51.3% (realized 56.8%, book-implied 45.8%, realized weight 0.50), half-width 4.7c (width x1.00), fee x1; type crypto daily; `class:priceBinary|underlying:SOL|expiry:20270103-0600|targetPrice:57.39|period:1d`
- **#98513 model:** perp 46690, sigma 49.4% (realized 47.1%, book-implied 52.7%, realized weight 0.60), half-width 7.5c (width x1.00), fee x2; type crypto binary; competition score 3.767 (0 bot/two-sided makers); `perp:BTC|priceDescription:the Hyperliquid BTC perp trade|seconds:90|threshold:47500|time:20270103-0800`
- **#98512 model:** perp 46690, sigma 49.4% (realized 47.1%, book-implied 52.7%, realized weight 0.60), half-width 7.4c (width x1.00), fee x2; type crypto binary; competition score 3.467 (0 bot/two-sided makers); `perp:BTC|priceDescription:the Hyperliquid BTC perp trade|seconds:90|threshold:46000|time:20270103-0800`

## Competition filter (this run)

Not-held markets that passed the other filters, scored on public prints of the last 6h. Skip when the spread is under 2c or 2+ known-bot / two-sided-maker addresses traded.

| Market | Spread | Prints | Known bots | Two-sided makers | Score | Result |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| #98513 BTC >= 47500 at 01-03 08:00 UTC (skew) | 11.3c | 16 | 0 | 0 | 3.767 | ok |
| #98512 BTC >= 46000 at 01-03 08:00 UTC (skew) | 10.4c | 10 | 0 | 0 | 3.467 | ok |
| #97796 HYPE >= 68 at 01-02 21:00 UTC (fox 60s VWAP) | 3.8c | 10 | 0 | 1 | 1.527 | ok |
| #97787 ETH >= 1480 at 01-02 21:00 UTC (fox 60s VWAP) | 4.2c | 20 | 0 | 1 | 1.405 | ok |
| #97793 BTC >= 46500 at 01-02 21:00 UTC (fox 60s VWAP) | 3.8c | 20 | 0 | 1 | 1.091 | ok |
| #97794 HYPE >= 69 at 01-02 21:00 UTC (fox 60s VWAP) | 3.1c | 12 | 0 | 1 | 1.024 | ok |
| #97792 BTC >= 47000 at 01-02 21:00 UTC (fox 60s VWAP) | 2.8c | 20 | 0 | 1 | 0.797 | ok |
| #87788 xyz:ANT >= 155 at 01-08 21:00 UTC (skew) | 15.3c | 0 | 0 | 0 | 0 | ok |
| #98366 BTC >= 46853 at 01-03 06:00 UTC (daily) | 1.6c | 20 | 0 | 1 | 0.366 | competition: spread under 2c |

## Why markets were skipped (this run)

| Reason | Markets |
| :--- | ---: |
| type sports | 224 |
| 24h volume < $200 | 94 |
| under 6h to expiry | 65 |
| type other | 51 |
| type touch | 35 |
| type range/scalar | 29 |
| empty/one-sided book | 13 |
| crypto market not daily | 6 |
| competition: spread under 2c | 1 |
| US hours: weekend | 1 |

## Self-grading

- **Fills graded:** 25 of 25 fills (179 shares) have at least one timed markout; timed horizons ok 72, pending 0, missing 3. Markout = PnL per share vs our fill price, from our side, against the later book mid (share-weighted).

| Market type | Side | +10m | +30m | +60m | At settlement |
| :--- | :--- | ---: | ---: | ---: | ---: |
| crypto daily | ask (sold YES / bought NO) | +1.97c (n=5) | +0.64c (n=6) | +0.82c (n=6) | -8.18c (n=4) |
| crypto daily | bid (bought YES) | +0.97c (n=1) | -5.05c (n=2) | -9.19c (n=2) | -23.84c (n=2) |
| crypto daily (fox VWAP) | ask (sold YES / bought NO) | -8.69c (n=1) | -7.01c (n=1) | -10.33c (n=1) | -46.86c (n=1) |
| crypto daily (fox VWAP) | bid (bought YES) | -7.32c (n=4) | -7.55c (n=4) | -16.16c (n=4) | -10.32c (n=3) |
| stock/index binary | ask (sold YES / bought NO) | +0.74c (n=4) | -2.96c (n=4) | -3.37c (n=4) | +43.23c (n=4) |
| stock/index binary | bid (bought YES) | -3.44c (n=7) | -7.29c (n=8) | -7.74c (n=8) | -34.12c (n=8) |
| **all** |  | -1.54c (n=22) | -4.51c (n=25) | -6.18c (n=25) | -9.11c (n=22) |

- **Calibration:** 76 settled markets scored (model fair and book mid from our last snapshot before expiry); 31 priced markets not settled/scored yet. Lower is better.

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
| B trend tilt | 6 (31) | -0.61c (n=6) | 31 | 0.1070 | 0.1177 |

- **Auto-tuning:** on, gated. Width needs 30 graded fills per type (range 0.8-2, <= 0.1/day); vol blend needs 20 settlements per type (range 0.3-0.7, <= 0.05/day).

| Market type | Width x | Realized-vol weight | Graded fills (gate) | Avg +30m markout | Settlements (gate) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| crypto daily | 1.00 | 0.50 | 8/30 | -0.58c | 12/20 |
| crypto binary | 1.00 | 0.60 | 0/30 | n/a | 21/20 |
| stock/index binary | 1.00 | 0.50 | 12/30 | -5.67c | 2/20 |
| crypto daily (fox VWAP) | 1.00 | 0.60 | 5/30 | -7.44c | 38/20 |

Tuning changes (latest 10):
- 01-02 00:03 UTC crypto binary vol_w 0.55 -> 0.6: realized-vol fair Brier 0.1455 beats book-implied 0.1652 over 20 settlements: more realized
- 01-01 21:18 UTC crypto binary vol_w 0.5 -> 0.55: realized-vol fair Brier 0.1455 beats book-implied 0.1652 over 20 settlements: more realized
- 01-01 00:02 UTC crypto daily (fox VWAP) vol_w 0.55 -> 0.6: realized-vol fair Brier 0.0619 beats book-implied 0.0721 over 27 settlements: more realized
- 12-31 21:02 UTC crypto daily (fox VWAP) vol_w 0.5 -> 0.55: realized-vol fair Brier 0.0664 beats book-implied 0.0764 over 25 settlements: more realized

Today's runs: [2027-01-02.md](2027-01-02.md).
