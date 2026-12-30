# HIP-4 paper market-maker: latest run

Run 1723 at 2026-12-30 11:11 UTC. **Paper only**: no wallet, no real orders.

- **Status:** OK
- **Markets worked:** 2 of max 8
- **Quotes resting:** 4 (4 new, 0 kept from earlier runs)
- **Fills this run:** none
- **Inventory:** flat
- **Equity:** $21.76 vs $30.00 start ($-8.24); cash $21.76, inventory $0.00
- **PnL:** realized $-8.24 (after fees), unrealized $+0.00; fees paid $0.0153
- **Drawdown guard:** ok
- **Trading rules:** on; US regular session closed (before the open); next macro release FOMC minutes 2026-12-30 14:00 ET (crypto/index pause ±30/30 min); shock pauses: #93442 until 11:22 UTC (book spread 6.8c is 2.2x its recent median)
- **Headlines:** 4 checked, 0 flagged, pauses active: SOL until 12:07 UTC
- **Notes:** #93951 headline tripwire: opening quotes paused until 2026-12-30 12:07 UTC; `21shares will close Ether, Solana and Dogecoin ETFs, 21shares says - Traders Union — The closure of 21shares Ether, Solana and Dogecoin ETFs is a negative structural development for institutional access.`

## Markets

| Market | State | Fair (band) | Book | Quotes | Position | Cost basis | Buying reserved | Inventory skew | Trend A/B |
| :--- | :--- | ---: | :--- | :--- | :--- | ---: | ---: | ---: | :--- |
| #93393 HYPE >= 63 at 12-30 21:00 UTC (fox 60s VWAP) | quote | 84.3c (74.6c-91.2c) | 81.9c / 85.5c | bid 4 @ 76.0c (open), ask 42 @ 92.7c (open) | flat | $0.00 | $6.11 | 0 | A control (perp +0.06%) |
| #93366 HYPE >= 66 at 12-30 21:00 UTC (fox 60s VWAP) | quote | 20.8c (14.1c-29.0c) | 19.8c / 23.1c | bid 23 @ 13.3c (open), ask 5 @ 28.3c (open) | flat | $0.00 | $6.64 | 0 | A control (perp +0.06%) |

- **#93393 model:** perp 64.6635, sigma 76.4% (realized 60.1%, book-implied 92.7%, realized weight 0.50), half-width 8.3c (width x1.00), fee x2; type crypto daily (fox VWAP); reference **proxy: HL HYPE perp mid (Outfox index = 1s VWAP of these perp trades)**, recent-print VWAP gap +1.5 bp (61 prints), 60s averaging in the variance; competition score 3.587 (0 bot/two-sided makers); `perp:HYPE|priceDescription:trade-second-vwap-v2 price grid https://outfox.trade/explorer/?perp=HYPE|seconds:60|threshold:63|time:20261230-2100`
- **#93366 model:** perp 64.6635, sigma 76.4% (realized 60.1%, book-implied 92.7%, realized weight 0.50), half-width 7.5c (width x1.00), fee x2; type crypto daily (fox VWAP); reference **proxy: HL HYPE perp mid (Outfox index = 1s VWAP of these perp trades)**, recent-print VWAP gap +1.5 bp (61 prints), 60s averaging in the variance; competition score 2.159 (0 bot/two-sided makers); `perp:HYPE|priceDescription:trade-second-vwap-v2 price grid https://outfox.trade/explorer/?perp=HYPE|seconds:60|threshold:66|time:20261230-2100`

## Competition filter (this run)

Not-held markets that passed the other filters, scored on public prints of the last 6h. Skip when the spread is under 2c or 2+ known-bot / two-sided-maker addresses traded.

| Market | Spread | Prints | Known bots | Two-sided makers | Score | Result |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| #93440 BTC >= 47000 at 12-30 21:00 UTC (out) | 26.0c | 2 | 0 | 0 | 5 | ok |
| #93393 HYPE >= 63 at 12-30 21:00 UTC (fox 60s VWAP) | 3.6c | 26 | 0 | 0 | 3.587 | ok |
| #93366 HYPE >= 66 at 12-30 21:00 UTC (fox 60s VWAP) | 3.2c | 12 | 0 | 0 | 2.159 | ok |
| #93951 SOL >= 60.162 at 12-31 06:00 UTC (daily) | 6.7c | 18 | 0 | 1 | 1.921 | ok |
| #93442 BTC >= 48000 at 12-30 21:00 UTC (out) | 3.1c | 20 | 0 | 1 | 0.691 | ok |
| #87794 xyz:NVDA >= 140 at 01-08 21:00 UTC (skew) | 9.2c | 0 | 0 | 0 | 0 | ok |
| #91885 xyz:SP500 >= 7420 at 01-04 21:00 UTC (skew) | 4.8c | 0 | 0 | 0 | 0 | ok |
| #87802 xyz:DRAM >= 38 at 01-08 21:00 UTC (skew) | 4.8c | 0 | 0 | 0 | 0 | ok |
| #93389 HYPE >= 64 at 12-30 21:00 UTC (fox 60s VWAP) | 1.9c | 8 | 0 | 1 | 0.501 | competition: spread under 2c |
| #93944 BTC >= 48663 at 12-31 06:00 UTC (daily) | 0.9c | 20 | 0 | 1 | 0.356 | competition: spread under 2c |
| #93382 HYPE >= 64 at 12-30 21:00 UTC (out) | 1.8c | 20 | 1 | 2 | 0.292 | competition: spread under 2c |
| #93384 HYPE >= 65 at 12-30 21:00 UTC (out) | 1.4c | 20 | 1 | 1 | 0.271 | competition: spread under 2c |
| #93443 BTC >= 48500 at 12-30 21:00 UTC (out) | 1.7c | 20 | 1 | 2 | 0.254 | competition: spread under 2c |
| #93444 BTC >= 49000 at 12-30 21:00 UTC (out) | 1.4c | 20 | 1 | 2 | 0.239 | competition: spread under 2c |

## Why markets were skipped (this run)

| Reason | Markets |
| :--- | ---: |
| type sports | 190 |
| 24h volume < $200 | 115 |
| type other | 45 |
| same-day stock/index/commodity strike | 30 |
| type range/scalar | 29 |
| type touch | 28 |
| under 6h to expiry | 9 |
| empty/one-sided book | 9 |
| competition: spread under 2c | 6 |
| headline tripwire | 1 |
| shock breaker: pause | 1 |
| US hours: before the open | 3 |

## Self-grading

- **Fills graded:** 15 of 15 fills (111 shares) have at least one timed markout; timed horizons ok 42, pending 0, missing 3. Markout = PnL per share vs our fill price, from our side, against the later book mid (share-weighted).

| Market type | Side | +10m | +30m | +60m | At settlement |
| :--- | :--- | ---: | ---: | ---: | ---: |
| crypto daily | ask (sold YES / bought NO) | n/a | +10.75c (n=1) | +10.35c (n=1) | n/a |
| crypto daily | bid (bought YES) | +0.97c (n=1) | -5.05c (n=2) | -9.19c (n=2) | -31.20c (n=1) |
| stock/index binary | ask (sold YES / bought NO) | +0.74c (n=4) | -2.96c (n=4) | -3.37c (n=4) | +43.23c (n=4) |
| stock/index binary | bid (bought YES) | -3.44c (n=7) | -7.29c (n=8) | -7.74c (n=8) | -34.12c (n=8) |
| **all** |  | -1.07c (n=12) | -5.46c (n=15) | -6.26c (n=15) | -7.59c (n=13) |

- **Calibration:** 16 settled markets scored (model fair and book mid from our last snapshot before expiry); 18 priced markets not settled/scored yet. Lower is better.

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
| B trend tilt | 2 (2) | +2.91c (n=2) | 3 | 0.0042 | 0.0105 |

- **Auto-tuning:** on, gated. Width needs 30 graded fills per type (range 0.8-2, <= 0.1/day); vol blend needs 20 settlements per type (range 0.3-0.7, <= 0.05/day).

| Market type | Width x | Realized-vol weight | Graded fills (gate) | Avg +30m markout | Settlements (gate) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| crypto daily | 1.00 | 0.50 | 3/30 | -3.73c | 4/20 |
| crypto binary | 1.00 | 0.50 | 0/30 | n/a | 2/20 |
| stock/index binary | 1.00 | 0.50 | 12/30 | -5.67c | 2/20 |
| crypto daily (fox VWAP) | 1.00 | 0.50 | 0/30 | n/a | 6/20 |

Tuning changes: none yet.

Today's runs: [2026-12-30.md](2026-12-30.md).
