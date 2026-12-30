# HIP-4 paper market-maker: latest run

Run 1962 at 2026-12-30 13:11 UTC. **Paper only**: no wallet, no real orders.

- **Status:** OK
- **Markets worked:** 5 of max 8
- **Quotes resting:** 9 (8 new, 1 kept from earlier runs)
- **Fills this run:** none
- **Inventory:** #93951 7 NO @ 44.3c
- **Equity:** $21.95 vs $30.00 start ($-8.05); cash $18.66, inventory $3.29
- **PnL:** realized $-8.24 (after fees), unrealized $+0.19; fees paid $0.0153
- **Drawdown guard:** ok
- **Trading rules:** on; US regular session closed (before the open); next macro release FOMC minutes 2026-12-30 14:00 ET (crypto/index pause ±30/30 min); shock pauses: #93385 until 13:27 UTC (book spread 6.3c is 2.3x its recent median)
- **Exit guard:** #93951 exit guard: step-limited bid to 47.8c (wanted 50.1c; previous 44.8c, max step)
- **Headlines:** 4 checked, 0 flagged, pauses active: none
- **Notes:** #93951 exit guard: step-limited bid to 47.8c (wanted 50.1c; previous 44.8c, max step)

## Markets

| Market | State | Fair (band) | Book | Quotes | Position | Cost basis | Buying reserved | Inventory skew | Trend A/B |
| :--- | :--- | ---: | :--- | :--- | :--- | ---: | ---: | ---: | :--- |
| #93951 SOL >= 60.162 at 12-31 06:00 UTC (daily) | reduce | 52.4c (51.0c-53.6c) | 50.0c / 56.0c | bid 7 @ 47.8c (reduce, kept) | 7 NO @ 44.3c | $3.10 | $0.00 | +0.74c (holding NO) | B tilt -0.81c (perp -0.08%) |
| #93389 HYPE >= 64 at 12-30 21:00 UTC (fox 60s VWAP) | quote | 86.4c (76.6c-92.9c) | 81.7c / 85.5c | bid 4 @ 78.2c (open), ask 57 @ 94.7c (open) | flat | $0.00 | $6.15 | 0 | A control (perp +0.25%) |
| #93362 BTC >= 48000 at 12-30 21:00 UTC (fox 60s VWAP) | quote | 82.8c (73.4c-89.7c) | 80.2c / 83.8c | bid 5 @ 74.6c (open), ask 34 @ 91.0c (open) | flat | $0.00 | $6.79 | 0 | A control (perp -0.20%) |
| #93378 HYPE >= 67 at 12-30 21:00 UTC (fox 60s VWAP) | quote | 13.0c (7.0c-22.4c) | 12.8c / 15.2c | bid 20 @ 5.2c (open), ask 2 @ 20.8c (open) | flat | $0.00 | $2.62 | 0 | B tilt +1.25c (perp +0.25%) |
| #93366 HYPE >= 66 at 12-30 21:00 UTC (fox 60s VWAP) | quote | 33.1c (28.2c-38.2c) | 33.2c / 35.8c | bid 4 @ 28.1c (open), ask 2 @ 38.2c (open) | flat | $0.00 | $2.36 | 0 | A control (perp +0.25%) |

- **#93951 model:** perp 60.2705, sigma 46.0% (realized 43.8%, book-implied 48.1%, realized weight 0.50), half-width 2.4c (width x1.00), fee x1; type crypto daily; `class:priceBinary|underlying:SOL|expiry:20261231-0600|targetPrice:60.162|period:1d`
- **#93389 model:** perp 65.4385, sigma 67.2% (realized 59.8%, book-implied 74.6%, realized weight 0.50), half-width 8.2c (width x1.00), fee x2; type crypto daily (fox VWAP); reference **proxy: HL HYPE perp mid (Outfox index = 1s VWAP of these perp trades)**, recent-print VWAP gap +0.1 bp (131 prints), 60s averaging in the variance; competition score 3.727 (0 bot/two-sided makers); `perp:HYPE|priceDescription:trade-second-vwap-v2 price grid https://outfox.trade/explorer/?perp=HYPE|seconds:60|threshold:64|time:20261230-2100`
- **#93362 model:** perp 48580.5, sigma 42.4% (realized 41.0%, book-implied 43.8%, realized weight 0.50), half-width 8.1c (width x1.00), fee x2; type crypto daily (fox VWAP); reference **proxy: HL BTC perp mid (Outfox index = 1s VWAP of these perp trades)**, recent-print VWAP gap +0.3 bp (102 prints), 60s averaging in the variance; competition score 3.651 (0 bot/two-sided makers); `perp:BTC|priceDescription:trade-second-vwap-v2 price grid https://outfox.trade/explorer/?perp=BTC|seconds:60|threshold:48000|time:20261230-2100`
- **#93378 model:** perp 65.4385, sigma 67.2% (realized 59.8%, book-implied 74.6%, realized weight 0.50), half-width 7.7c (width x1.00), fee x2; type crypto daily (fox VWAP); reference **proxy: HL HYPE perp mid (Outfox index = 1s VWAP of these perp trades)**, recent-print VWAP gap +0.1 bp (131 prints), 60s averaging in the variance; competition score 2.359 (0 bot/two-sided makers); `perp:HYPE|priceDescription:trade-second-vwap-v2 price grid https://outfox.trade/explorer/?perp=HYPE|seconds:60|threshold:67|time:20261230-2100`
- **#93366 model:** perp 65.4385, sigma 67.2% (realized 59.8%, book-implied 74.6%, realized weight 0.50), half-width 5.0c (width x1.00), fee x2; type crypto daily (fox VWAP); reference **proxy: HL HYPE perp mid (Outfox index = 1s VWAP of these perp trades)**, recent-print VWAP gap +0.1 bp (131 prints), 60s averaging in the variance; competition score 1.711 (0 bot/two-sided makers); `perp:HYPE|priceDescription:trade-second-vwap-v2 price grid https://outfox.trade/explorer/?perp=HYPE|seconds:60|threshold:66|time:20261230-2100`

## Competition filter (this run)

Not-held markets that passed the other filters, scored on public prints of the last 6h. Skip when the spread is under 2c or 2+ known-bot / two-sided-maker addresses traded.

| Market | Spread | Prints | Known bots | Two-sided makers | Score | Result |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| #93389 HYPE >= 64 at 12-30 21:00 UTC (fox 60s VWAP) | 3.7c | 8 | 0 | 0 | 3.727 | ok |
| #93362 BTC >= 48000 at 12-30 21:00 UTC (fox 60s VWAP) | 3.7c | 12 | 0 | 0 | 3.651 | ok |
| #93378 HYPE >= 67 at 12-30 21:00 UTC (fox 60s VWAP) | 2.4c | 22 | 0 | 0 | 2.359 | ok |
| #93366 HYPE >= 66 at 12-30 21:00 UTC (fox 60s VWAP) | 2.6c | 12 | 0 | 0 | 1.711 | ok |
| #93385 HYPE >= 66 at 12-30 21:00 UTC (out) | 2.4c | 2 | 0 | 0 | 0.805 | ok |
| #93387 HYPE >= 67 at 12-30 21:00 UTC (out) | 2.1c | 0 | 0 | 0 | 0 | ok |
| #87794 xyz:NVDA >= 140 at 01-08 21:00 UTC (skew) | 10.2c | 0 | 0 | 0 | 0 | ok |
| #91885 xyz:SP500 >= 7420 at 01-04 21:00 UTC (skew) | 4.8c | 0 | 0 | 0 | 0 | ok |
| #87802 xyz:DRAM >= 38 at 01-08 21:00 UTC (skew) | 5.2c | 0 | 0 | 0 | 0 | ok |
| #93944 BTC >= 48663 at 12-31 06:00 UTC (daily) | 1.2c | 20 | 0 | 0 | 1.168 | competition: spread under 2c |
| #93382 HYPE >= 64 at 12-30 21:00 UTC (out) | 3.9c | 20 | 1 | 1 | 0.703 | competition: 2+ known-bot/two-sided makers |
| #93442 BTC >= 48000 at 12-30 21:00 UTC (out) | 1.8c | 20 | 1 | 1 | 0.507 | competition: spread under 2c |
| #93444 BTC >= 49000 at 12-30 21:00 UTC (out) | 1.6c | 20 | 2 | 1 | 0.269 | competition: spread under 2c |
| #93443 BTC >= 48500 at 12-30 21:00 UTC (out) | 0.8c | 20 | 2 | 4 | 0.081 | competition: spread under 2c |

## Why markets were skipped (this run)

| Reason | Markets |
| :--- | ---: |
| type sports | 190 |
| 24h volume < $200 | 110 |
| type other | 45 |
| same-day stock/index/commodity strike | 33 |
| type range/scalar | 29 |
| type touch | 28 |
| under 6h to expiry | 9 |
| empty/one-sided book | 7 |
| competition: spread under 2c | 4 |
| competition: 2+ known-bot/two-sided makers | 1 |
| shock breaker: pause | 1 |
| US hours: before the open | 3 |

## Self-grading

- **Fills graded:** 16 of 16 fills (118 shares) have at least one timed markout; timed horizons ok 43, pending 2, missing 3. Markout = PnL per share vs our fill price, from our side, against the later book mid (share-weighted).

| Market type | Side | +10m | +30m | +60m | At settlement |
| :--- | :--- | ---: | ---: | ---: | ---: |
| crypto daily | ask (sold YES / bought NO) | +3.73c (n=1) | +10.75c (n=1) | +10.35c (n=1) | n/a |
| crypto daily | bid (bought YES) | +0.97c (n=1) | -5.05c (n=2) | -9.19c (n=2) | -31.20c (n=1) |
| stock/index binary | ask (sold YES / bought NO) | +0.74c (n=4) | -2.96c (n=4) | -3.37c (n=4) | +43.23c (n=4) |
| stock/index binary | bid (bought YES) | -3.44c (n=7) | -7.29c (n=8) | -7.74c (n=8) | -34.12c (n=8) |
| **all** |  | -0.70c (n=13) | -5.46c (n=15) | -6.26c (n=15) | -7.59c (n=13) |

- **Calibration:** 16 settled markets scored (model fair and book mid from our last snapshot before expiry); 20 priced markets not settled/scored yet. Lower is better.

| Market type | Settled | Model Brier | Book Brier | Model log loss | Book log loss | Avg hours before expiry |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| crypto binary | 3 | 0.1197 | 0.0419 | 0.3762 | 0.2189 | 11.2 |
| crypto daily | 5 | 0.1582 | 0.1569 | 0.4718 | 0.4732 | 6.9 |
| crypto daily (fox VWAP) | 6 | 0.1069 | 0.1323 | 0.3669 | 0.4244 | 1.3 |
| stock/index binary | 2 | 0.1623 | 0.1512 | 0.4926 | 0.4634 | 6.5 |
| **all** | 16 | 0.1323 | 0.1254 | 0.4171 | 0.4060 | |

- **Trend-tilt A/B test:** on. Group B moves S by 0.5 x the perp's last 30-min return (fair change capped at 3c); group A gets no tilt. Groups are fixed per market by a hash of the outcome id; fills and markets from before the test are not counted.

| Group | Fills (shares) | Avg +30m markout | Settled markets | Model Brier | Book Brier |
| :--- | ---: | ---: | ---: | ---: | ---: |
| A control | 0 (0) | n/a (n=0) | 1 | 0.7446 | 0.7286 |
| B trend tilt | 3 (9) | +2.91c (n=2) | 3 | 0.0042 | 0.0105 |

- **Auto-tuning:** on, gated. Width needs 30 graded fills per type (range 0.8-2, <= 0.1/day); vol blend needs 20 settlements per type (range 0.3-0.7, <= 0.05/day).

| Market type | Width x | Realized-vol weight | Graded fills (gate) | Avg +30m markout | Settlements (gate) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| crypto daily | 1.00 | 0.50 | 3/30 | -3.73c | 4/20 |
| crypto binary | 1.00 | 0.50 | 0/30 | n/a | 2/20 |
| stock/index binary | 1.00 | 0.50 | 12/30 | -5.67c | 2/20 |
| crypto daily (fox VWAP) | 1.00 | 0.50 | 0/30 | n/a | 6/20 |

Tuning changes: none yet.

Today's runs: [2026-12-30.md](2026-12-30.md).
