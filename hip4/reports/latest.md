# HIP-4 paper market-maker: latest run

Run 1393 at 2026-12-30 07:11 UTC. **Paper only**: no wallet, no real orders.

- **Status:** OK
- **Markets worked:** 1 of max 8
- **Quotes resting:** 2 (2 new, 0 kept from earlier runs)
- **Fills this run:** none
- **Inventory:** flat
- **Equity:** $21.76 vs $30.00 start ($-8.24); cash $21.76, inventory $0.00
- **PnL:** realized $-8.24 (after fees), unrealized $+0.00; fees paid $0.0153
- **Drawdown guard:** ok
- **Trading rules:** on; US regular session closed (before the open); next macro release FOMC minutes 2026-12-30 14:00 ET (crypto/index pause ±30/30 min); shock pauses: none
- **Headlines:** 5 checked, 0 flagged, pauses active: HYPE until 07:42 UTC, SOL until 07:42 UTC
- **Notes:** #93951 headline tripwire: opening quotes paused until 2026-12-30 07:42 UTC; `21Shares Expands US Crypto ETF Closures to Nine With ETH, SOL and DOGE Funds - Cryptonews.net — The expansion of crypto ETF closures to include SOL is a significant negative regulatory and product development event.`; #93389 headline tripwire: opening quotes paused until 2026-12-30 07:42 UTC; `Hyperliquid’s Wall Street Ambitions Clouded by US Perps Ruling - Bloomberg.com — Regulatory rulings affecting perpetual swaps in the US pose a significant potential hurdle for Hyperliquid's business model.`

## Markets

| Market | State | Fair (band) | Book | Quotes | Position | Cost basis | Buying reserved | Inventory skew | Trend A/B |
| :--- | :--- | ---: | :--- | :--- | :--- | ---: | ---: | ---: | :--- |
| #93364 BTC >= 47900 at 12-30 21:00 UTC (fox 60s VWAP) | quote | 79.9c (71.1c-86.9c) | 80.6c / 86.9c | bid 5 @ 72.0c (open), ask 25 @ 87.9c (open) | flat | $0.00 | $6.62 | 0 | B tilt +0.69c (perp +0.09%) |

- **#93364 model:** perp 48610.5, sigma 45.0% (realized 41.1%, book-implied 49.0%, realized weight 0.50), half-width 7.9c (width x1.00), fee x2; type crypto daily (fox VWAP); reference **proxy: HL BTC perp mid (Outfox index = 1s VWAP of these perp trades)**, recent-print VWAP gap +5.1 bp (10 prints), 60s averaging in the variance; competition score 6.302 (0 bot/two-sided makers); `perp:BTC|priceDescription:1s VWAP (size weighted; carry; 1d) https://outfox.trade/explorer/?perp=BTC|seconds:60|threshold:47900|time:20261230-2100`

## Competition filter (this run)

Not-held markets that passed the other filters, scored on public prints of the last 6h. Skip when the spread is under 2c or 2+ known-bot / two-sided-maker addresses traded.

| Market | Spread | Prints | Known bots | Two-sided makers | Score | Result |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| #93440 BTC >= 47000 at 12-30 21:00 UTC (out) | 23.7c | 8 | 0 | 0 | 15 | ok |
| #93364 BTC >= 47900 at 12-30 21:00 UTC (fox 60s VWAP) | 6.3c | 20 | 0 | 0 | 6.302 | ok |
| #93393 HYPE >= 63 at 12-30 21:00 UTC (fox 60s VWAP) | 3.0c | 20 | 0 | 1 | 1.215 | ok |
| #93951 SOL >= 60.162 at 12-31 06:00 UTC (daily) | 3.8c | 16 | 0 | 1 | 1.078 | ok |
| #93389 HYPE >= 64 at 12-30 21:00 UTC (fox 60s VWAP) | 3.3c | 6 | 0 | 1 | 0.881 | ok |
| #87795 xyz:NVDA >= 145 at 01-08 21:00 UTC (skew) | 8.5c | 0 | 0 | 0 | 0 | ok |
| #87794 xyz:NVDA >= 140 at 01-08 21:00 UTC (skew) | 8.6c | 0 | 0 | 0 | 0 | ok |
| #91885 xyz:SP500 >= 7420 at 01-04 21:00 UTC (skew) | 4.6c | 0 | 0 | 0 | 0 | ok |
| #87802 xyz:DRAM >= 38 at 01-08 21:00 UTC (skew) | 5.1c | 0 | 0 | 0 | 0 | ok |
| #93445 BTC >= 49500 at 12-30 21:00 UTC (out) | 6.9c | 16 | 1 | 1 | 1.534 | competition: 2+ known-bot/two-sided makers |
| #93944 BTC >= 48663 at 12-31 06:00 UTC (daily) | 1.8c | 20 | 0 | 0 | 1.2 | competition: spread under 2c |
| #93384 HYPE >= 65 at 12-30 21:00 UTC (out) | 1.9c | 20 | 0 | 1 | 0.53 | competition: spread under 2c |
| #93442 BTC >= 48000 at 12-30 21:00 UTC (out) | 1.9c | 20 | 1 | 2 | 0.348 | competition: spread under 2c |
| #93444 BTC >= 49000 at 12-30 21:00 UTC (out) | 1.6c | 20 | 1 | 1 | 0.311 | competition: spread under 2c |
| #93443 BTC >= 48500 at 12-30 21:00 UTC (out) | 1.1c | 20 | 1 | 1 | 0.243 | competition: spread under 2c |

## Why markets were skipped (this run)

| Reason | Markets |
| :--- | ---: |
| type sports | 194 |
| 24h volume < $200 | 112 |
| type other | 45 |
| same-day stock/index/commodity strike | 30 |
| type touch | 29 |
| type range/scalar | 29 |
| under 6h to expiry | 14 |
| empty/one-sided book | 6 |
| competition: spread under 2c | 6 |
| competition: 2+ known-bot/two-sided makers | 1 |
| headline tripwire | 2 |
| US hours: before the open | 4 |

## Self-grading

- **Fills graded:** 15 of 15 fills (111 shares) have at least one timed markout; timed horizons ok 42, pending 0, missing 3. Markout = PnL per share vs our fill price, from our side, against the later book mid (share-weighted).

| Market type | Side | +10m | +30m | +60m | At settlement |
| :--- | :--- | ---: | ---: | ---: | ---: |
| crypto daily | ask (sold YES / bought NO) | n/a | +10.75c (n=1) | +10.35c (n=1) | n/a |
| crypto daily | bid (bought YES) | +0.97c (n=1) | -5.05c (n=2) | -9.19c (n=2) | -31.20c (n=1) |
| stock/index binary | ask (sold YES / bought NO) | +0.74c (n=4) | -2.96c (n=4) | -3.37c (n=4) | +43.23c (n=4) |
| stock/index binary | bid (bought YES) | -3.44c (n=7) | -7.29c (n=8) | -7.74c (n=8) | -34.12c (n=8) |
| **all** |  | -1.07c (n=12) | -5.46c (n=15) | -6.26c (n=15) | -7.59c (n=13) |

- **Calibration:** 15 settled markets scored (model fair and book mid from our last snapshot before expiry); 17 priced markets not settled/scored yet. Lower is better.

| Market type | Settled | Model Brier | Book Brier | Model log loss | Book log loss | Avg hours before expiry |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| crypto binary | 2 | 0.1744 | 0.0550 | 0.5109 | 0.2613 | 12.4 |
| crypto daily | 5 | 0.1582 | 0.1569 | 0.4718 | 0.4732 | 6.9 |
| crypto daily (fox VWAP) | 6 | 0.1069 | 0.1323 | 0.3669 | 0.4244 | 1.3 |
| stock/index binary | 2 | 0.1623 | 0.1512 | 0.4926 | 0.4634 | 6.5 |
| **all** | 15 | 0.1404 | 0.1327 | 0.4378 | 0.4241 | |

- **Trend-tilt A/B test:** on. Group B moves S by 0.5 x the perp's last 30-min return (fair change capped at 3c); group A gets no tilt. Groups are fixed per market by a hash of the outcome id; fills and markets from before the test are not counted.

| Group | Fills (shares) | Avg +30m markout | Settled markets | Model Brier | Book Brier |
| :--- | ---: | ---: | ---: | ---: | ---: |
| A control | 0 (0) | n/a (n=0) | 1 | 0.7446 | 0.7286 |
| B trend tilt | 2 (2) | +2.91c (n=2) | 2 | 0.0012 | 0.0078 |

- **Auto-tuning:** on, gated. Width needs 30 graded fills per type (range 0.8-2, <= 0.1/day); vol blend needs 20 settlements per type (range 0.3-0.7, <= 0.05/day).

| Market type | Width x | Realized-vol weight | Graded fills (gate) | Avg +30m markout | Settlements (gate) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| crypto daily | 1.00 | 0.50 | 3/30 | -3.73c | 4/20 |
| crypto binary | 1.00 | 0.50 | 0/30 | n/a | 1/20 |
| stock/index binary | 1.00 | 0.50 | 12/30 | -5.67c | 2/20 |
| crypto daily (fox VWAP) | 1.00 | 0.50 | 0/30 | n/a | 6/20 |

Tuning changes: none yet.

Today's runs: [2026-12-30.md](2026-12-30.md).
