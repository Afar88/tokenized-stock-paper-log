# HIP-4 paper market-maker: latest run

Run 2122 at 2026-12-30 14:12 UTC. **Paper only**: no wallet, no real orders.

- **Status:** OK
- **Markets worked:** 4 of max 8
- **Quotes resting:** 7 (3 new, 4 kept from earlier runs)
- **Fills this run:** none
- **Inventory:** #93951 7 NO @ 44.3c
- **Equity:** $21.61 vs $30.00 start ($-8.39); cash $18.66, inventory $2.94
- **PnL:** realized $-8.24 (after fees), unrealized $-0.16; fees paid $0.0153
- **Drawdown guard:** ok
- **Trading rules:** on; US regular session closed (before the open); next macro release FOMC minutes 2026-12-30 14:00 ET (crypto/index pause ±30/30 min); shock pauses: #93951 until 14:15 UTC (book spread 13.2c is 2.2x its recent median)
- **Exit guard:** #93951 exit guard: held bid at 47.4c (wanted 53.9c; shock breaker pause)
- **Headlines:** 12 checked, 0 flagged, pauses active: none
- **Notes:** #93951 shock breaker until 14:15 UTC (book spread 13.2c is 2.2x its recent median): closing quotes only; #93951 exit guard: held bid at 47.4c (wanted 53.9c; shock breaker pause)

## Markets

| Market | State | Fair (band) | Book | Quotes | Position | Cost basis | Buying reserved | Inventory skew | Trend A/B |
| :--- | :--- | ---: | :--- | :--- | :--- | ---: | ---: | ---: | :--- |
| #93951 SOL >= 60.162 at 12-31 06:00 UTC (daily) | reduce | 61.3c (58.0c-64.3c) | 53.8c / 62.1c | bid 7 @ 47.4c (reduce, kept) | 7 NO @ 44.3c | $3.10 | $0.00 | +1.03c (holding NO) | B tilt +2.54c (perp +0.27%) |
| #93366 HYPE >= 66 at 12-30 21:00 UTC (fox 60s VWAP) | quote | 40.5c (37.6c-43.3c) | 40.4c / 43.7c | ask 6 @ 43.6c (open, kept), bid 8 @ 37.5c (open) | flat | $0.00 | $6.38 | 0 | A control (perp +0.64%) |
| #93378 HYPE >= 67 at 12-30 21:00 UTC (fox 60s VWAP) | quote | 15.4c (9.2c-24.8c) | 16.9c / 19.9c | bid 40 @ 7.5c (open), ask 4 @ 23.3c (open) | flat | $0.00 | $6.07 | 0 | B tilt +3.00c (perp +0.64%) |
| #93445 BTC >= 49500 at 12-30 21:00 UTC (out) | quote | 15.0c (8.8c-24.5c) | 13.9c / 17.3c | bid 43 @ 7.1c (open, kept), ask 4 @ 22.9c (open, kept) | flat | $0.00 | $6.14 | 0 | B tilt +2.73c (perp +0.31%) |

- **#93951 model:** perp 60.4465, sigma 48.2% (realized 43.8%, book-implied 52.5%, realized weight 0.50), half-width 3.3c (width x1.00), fee x1; type crypto daily; `class:priceBinary|underlying:SOL|expiry:20261231-0600|targetPrice:60.162|period:1d`
- **#93366 model:** perp 65.7475, sigma 59.1% (realized 60.0%, book-implied 58.2%, realized weight 0.50), half-width 2.9c (width x1.00), fee x2; type crypto daily (fox VWAP); reference **proxy: HL HYPE perp mid (Outfox index = 1s VWAP of these perp trades)**, recent-print VWAP gap +0.4 bp (88 prints), 60s averaging in the variance; competition score 2.178 (0 bot/two-sided makers); `perp:HYPE|priceDescription:trade-second-vwap-v2 price grid https://outfox.trade/explorer/?perp=HYPE|seconds:60|threshold:66|time:20261230-2100`
- **#93378 model:** perp 65.7475, sigma 59.1% (realized 60.0%, book-implied 58.2%, realized weight 0.50), half-width 7.8c (width x1.00), fee x2; type crypto daily (fox VWAP); reference **proxy: HL HYPE perp mid (Outfox index = 1s VWAP of these perp trades)**, recent-print VWAP gap +0.4 bp (88 prints), 60s averaging in the variance; competition score 1.997 (0 bot/two-sided makers); `perp:HYPE|priceDescription:trade-second-vwap-v2 price grid https://outfox.trade/explorer/?perp=HYPE|seconds:60|threshold:67|time:20261230-2100`
- **#93445 model:** perp 48798.5, sigma 44.3% (realized 40.7%, book-implied 47.9%, realized weight 0.50), half-width 7.8c (width x1.00), fee x2; type crypto binary; competition score 1.693 (1 bot/two-sided makers); `perp:BTC|priceDescription:BTC-USDC perp mark|seconds:60|threshold:49500|time:20261230-2100`

## Competition filter (this run)

Not-held markets that passed the other filters, scored on public prints of the last 6h. Skip when the spread is under 2c or 2+ known-bot / two-sided-maker addresses traded.

| Market | Spread | Prints | Known bots | Two-sided makers | Score | Result |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| #93366 HYPE >= 66 at 12-30 21:00 UTC (fox 60s VWAP) | 3.3c | 10 | 0 | 0 | 2.178 | ok |
| #93378 HYPE >= 67 at 12-30 21:00 UTC (fox 60s VWAP) | 3.0c | 16 | 0 | 0 | 1.997 | ok |
| #93445 BTC >= 49500 at 12-30 21:00 UTC (out) | 3.4c | 8 | 1 | 0 | 1.693 | ok |
| #87794 xyz:NVDA >= 140 at 01-08 21:00 UTC (skew) | 9.2c | 0 | 0 | 0 | 0 | ok |
| #91885 xyz:SP500 >= 7420 at 01-04 21:00 UTC (skew) | 4.9c | 0 | 0 | 0 | 0 | ok |
| #87802 xyz:DRAM >= 38 at 01-08 21:00 UTC (skew) | 5.2c | 0 | 0 | 0 | 0 | ok |
| #93944 BTC >= 48663 at 12-31 06:00 UTC (daily) | 1.6c | 20 | 0 | 1 | 0.446 | competition: spread under 2c |
| #93444 BTC >= 49000 at 12-30 21:00 UTC (out) | 1.4c | 20 | 2 | 2 | 0.172 | competition: spread under 2c |
| #93443 BTC >= 48500 at 12-30 21:00 UTC (out) | 1.0c | 20 | 2 | 2 | 0.147 | competition: spread under 2c |

## Why markets were skipped (this run)

| Reason | Markets |
| :--- | ---: |
| type sports | 190 |
| 24h volume < $200 | 108 |
| type other | 45 |
| same-day stock/index/commodity strike | 34 |
| type range/scalar | 29 |
| type touch | 28 |
| under 6h to expiry | 11 |
| empty/one-sided book | 11 |
| competition: spread under 2c | 3 |
| US hours: before the open | 3 |

## Self-grading

- **Fills graded:** 16 of 16 fills (118 shares) have at least one timed markout; timed horizons ok 45, pending 0, missing 3. Markout = PnL per share vs our fill price, from our side, against the later book mid (share-weighted).

| Market type | Side | +10m | +30m | +60m | At settlement |
| :--- | :--- | ---: | ---: | ---: | ---: |
| crypto daily | ask (sold YES / bought NO) | +3.73c (n=1) | +5.58c (n=2) | -0.52c (n=2) | n/a |
| crypto daily | bid (bought YES) | +0.97c (n=1) | -5.05c (n=2) | -9.19c (n=2) | -31.20c (n=1) |
| stock/index binary | ask (sold YES / bought NO) | +0.74c (n=4) | -2.96c (n=4) | -3.37c (n=4) | +43.23c (n=4) |
| stock/index binary | bid (bought YES) | -3.44c (n=7) | -7.29c (n=8) | -7.74c (n=8) | -34.12c (n=8) |
| **all** |  | -0.70c (n=13) | -4.85c (n=16) | -6.02c (n=16) | -7.59c (n=13) |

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
| B trend tilt | 3 (9) | +4.41c (n=3) | 3 | 0.0042 | 0.0105 |

- **Auto-tuning:** on, gated. Width needs 30 graded fills per type (range 0.8-2, <= 0.1/day); vol blend needs 20 settlements per type (range 0.3-0.7, <= 0.05/day).

| Market type | Width x | Realized-vol weight | Graded fills (gate) | Avg +30m markout | Settlements (gate) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| crypto daily | 1.00 | 0.50 | 4/30 | -0.57c | 4/20 |
| crypto binary | 1.00 | 0.50 | 0/30 | n/a | 2/20 |
| stock/index binary | 1.00 | 0.50 | 12/30 | -5.67c | 2/20 |
| crypto daily (fox VWAP) | 1.00 | 0.50 | 0/30 | n/a | 6/20 |

Tuning changes: none yet.

Today's runs: [2026-12-30.md](2026-12-30.md).
