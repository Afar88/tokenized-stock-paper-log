# HIP-4 paper market-maker: latest run

Run 183 at 2026-12-29 18:15 UTC. **Paper only**: no wallet, no real orders.

- **Status:** OK
- **Markets worked:** 3 of max 3
- **Quotes resting:** 4 (0 new, 4 kept from earlier runs)
- **Fills this run:** none
- **Inventory:** #91995 25 YES @ 12.1c; #92468 10 YES @ 31.2c
- **Equity:** $25.76 vs $30.00 start ($-4.24); cash $21.71, inventory $4.05
- **PnL:** realized $-2.15 (after fees), unrealized $-2.10; fees paid $0.0151
- **Drawdown guard:** ok
- **Trading rules:** on; US regular session open; next macro release FOMC minutes 2026-12-30 14:00 ET (crypto/index pause ±30/30 min); shock pauses: #92468 until 18:27 UTC (book spread 2.5c is 2.1x its recent median); #91895 until 18:45 UTC (HYPE perp moved 1.62% in 10 min (> 1%))
- **Exit guard:** #92468 exit guard: held ask at 23.4c (wanted 19.0c; shock breaker pause)
- **Notes:** #91995 empty/one-sided book; marked at cost; #91995 empty/one-sided book: no opening quotes or top-ups, reduce only; we leave it once flat; #92468 shock breaker until 18:27 UTC (book spread 2.5c is 2.1x its recent median): closing quotes only; #92468 exit guard: held ask at 23.4c (wanted 19.0c; shock breaker pause)

## Markets

| Market | State | Fair (band) | Book | Quotes | Position | Cost basis | Buying reserved |
| :--- | :--- | ---: | :--- | :--- | :--- | ---: | ---: |
| #91995 xyz:GOLD >= 3597.1 at 12-29 22:00 UTC (out) | reduce only (bad book) | 0.3c (0.0c-3.3c) | n/a / 4.0c | ask 25 @ 2.0c (reduce, kept) | 25 YES @ 12.1c | $3.02 | $0.00 |
| #92468 BTC >= 49030 at 12-30 06:00 UTC (daily) | reduce | 11.3c (5.4c-20.7c) | 9.5c / 10.9c | ask 10 @ 23.4c (reduce, kept) | 10 YES @ 31.2c | $3.12 | $0.00 |
| #91911 ETH >= 1520 at 12-29 21:00 UTC (fox 60s VWAP) | quote | 79.9c (71.1c-86.9c) | 76.3c / 82.9c | bid 5 @ 71.7c (open, kept), ask 25 @ 87.6c (open, kept) | flat | $0.00 | $6.69 |

- **#91995 model:** perp 3553.65, sigma 21.3% (realized 16.4%, book-implied n/a, realized weight 0.50), half-width 1.6c (width x1.00), fee x2; type stock/index binary; `perp:xyz:GOLD|priceDescription:xyz:GOLD-USDC perp mark|seconds:60|threshold:3597.1|time:20261229-2200`
- **#92468 model:** perp 47950.5, sigma 50.5% (realized 52.7%, book-implied 48.3%, realized weight 0.50), half-width 7.7c (width x1.00), fee x1; type crypto daily; `class:priceBinary|underlying:BTC|expiry:20261230-0600|targetPrice:49030|period:1d`
- **#91911 model:** perp 1531.75, sigma 51.6% (realized 50.8%, book-implied 52.4%, realized weight 0.50), half-width 7.9c (width x1.00), fee x2; type crypto daily (fox VWAP); reference **proxy: HL ETH perp mid (Outfox index = 1s VWAP of these perp trades)**, recent-print VWAP gap -4.1 bp (66 prints), 60s averaging in the variance; competition score 4.383 (0 bot/two-sided makers); `perp:ETH|priceDescription:trade-second-vwap-v2 price grid https://outfox.trade/explorer/?perp=ETH|seconds:60|threshold:1520|time:20261229-2100`

## Competition filter (this run)

Not-held markets that passed the other filters, scored on public prints of the last 6h. Skip when the spread is under 2c or 2+ known-bot / two-sided-maker addresses traded.

| Market | Spread | Prints | Known bots | Two-sided makers | Score | Result |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| #91895 HYPE >= 67 at 12-29 21:00 UTC (fox 60s VWAP) | 23.8c | 20 | 0 | 0 | 5 | ok |
| #91911 ETH >= 1520 at 12-29 21:00 UTC (fox 60s VWAP) | 6.6c | 26 | 0 | 0 | 4.383 | ok |
| #91894 HYPE >= 65 at 12-29 21:00 UTC (fox 60s VWAP) | 16.6c | 20 | 0 | 1 | 4.286 | ok |
| #91900 HYPE >= 64 at 12-29 21:00 UTC (fox 60s VWAP) | 27.8c | 20 | 0 | 1 | 4 | ok |
| #91903 HYPE >= 63 at 12-29 21:00 UTC (fox 60s VWAP) | 25.0c | 20 | 0 | 1 | 4 | ok |
| #87795 xyz:NVDA >= 145 at 01-08 21:00 UTC (skew) | 8.4c | 2 | 0 | 0 | 2.8 | ok |
| #91898 BTC >= 48000 at 12-29 21:00 UTC (fox 60s VWAP) | 5.0c | 20 | 0 | 1 | 0.556 | ok |

## Why markets were skipped (this run)

| Reason | Markets |
| :--- | ---: |
| type sports | 177 |
| 24h volume < $500 | 87 |
| under 6h to expiry | 58 |
| type other | 39 |
| type touch | 29 |
| type range/scalar | 29 |
| empty/one-sided book | 6 |
| expired | 5 |
| spread over 30c | 1 |
| held market: empty/one-sided book (reduce only) | 1 |
| shock breaker: tripped | 1 |

## Self-grading

- **Fills graded:** 13 of 13 fills (109 shares) have at least one timed markout; timed horizons ok 38, pending 0, missing 1. Markout = PnL per share vs our fill price, from our side, against the later book mid (share-weighted).

| Market type | Side | +10m | +30m | +60m | At settlement |
| :--- | :--- | ---: | ---: | ---: | ---: |
| crypto daily | bid (bought YES) | +0.97c (n=1) | -5.06c (n=1) | -9.66c (n=1) | n/a |
| stock/index binary | ask (sold YES / bought NO) | +0.74c (n=4) | -2.96c (n=4) | -3.37c (n=4) | n/a |
| stock/index binary | bid (bought YES) | -3.44c (n=7) | -7.29c (n=8) | -7.74c (n=8) | n/a |
| **all** |  | -1.07c (n=12) | -5.61c (n=13) | -6.43c (n=13) | n/a |

- **Calibration:** 1 settled markets scored (model fair and book mid from our last snapshot before expiry); 7 priced markets not settled/scored yet. Lower is better.

| Market type | Settled | Model Brier | Book Brier | Model log loss | Book log loss | Avg hours before expiry |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| crypto daily | 1 | 0.0204 | 0.0179 | 0.1541 | 0.1437 | 6.1 |
| **all** | 1 | 0.0204 | 0.0179 | 0.1541 | 0.1437 | |

- **Auto-tuning:** on, gated. Width needs 30 graded fills per type (range 0.8-2, <= 0.1/day); vol blend needs 20 settlements per type (range 0.3-0.7, <= 0.05/day).

| Market type | Width x | Realized-vol weight | Graded fills (gate) | Avg +30m markout | Settlements (gate) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| crypto daily | 1.00 | 0.50 | 1/30 | -5.06c | 1/20 |
| crypto binary | 1.00 | 0.50 | 0/30 | n/a | 0/20 |
| stock/index binary | 1.00 | 0.50 | 12/30 | -5.67c | 0/20 |
| crypto daily (fox VWAP) | 1.00 | 0.50 | 0/30 | n/a | 0/20 |

Tuning changes: none yet.

Today's runs: [2026-12-29.md](2026-12-29.md).
