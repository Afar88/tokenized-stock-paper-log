# HIP-4 paper market-maker: latest run

Run 2731 at 2026-12-31 16:12 UTC. **Paper only**: no wallet, no real orders.

- **Status:** OK
- **Markets worked:** 3 of max 8
- **Quotes resting:** 5 (0 new, 5 kept from earlier runs)
- **Fills this run:** none
- **Inventory:** #94839 3 YES @ 41.0c
- **Equity:** $15.04 vs $30.00 start ($-14.96); cash $14.28, inventory $0.76
- **PnL:** realized $-14.49 (after fees), unrealized $-0.47; fees paid $0.0153
- **Drawdown guard:** ok
- **Trading rules:** on; US regular session open; next macro release NFP 2027-01-08 08:30 ET (crypto/index pause ±30/30 min); shock pauses: #87663 until 16:26 UTC (HYPE perp moved 1.04% in 10 min (> 1%)); #94839 until 16:30 UTC (BTC perp moved 1.03% in 10 min (> 1%)); #94834 until 16:32 UTC (HYPE perp moved 1.31% in 10 min (> 1%))
- **Exit guard:** #94839 exit guard: held ask at 46.5c (wanted 30.1c; shock breaker pause, headline pause)
- **Headlines:** 10 checked, 0 flagged, pauses active: BTC until 17:07 UTC
- **Notes:** #94839 headline tripwire: opening quotes paused until 2026-12-31 17:07 UTC; `'NYE day massacre': Bond market melts down, hitting bitcoin, as Trump approves copper tariffs, mulls Iran strikes - CoinDesk — The headline reports major geopolitical and macroeconomic shock events including military strike considerations and new tariffs that are impacting risk assets including bitcoin.`; #94839 shock breaker until 16:30 UTC (BTC perp moved 1.03% in 10 min (> 1%)): closing quotes only; #94839 exit guard: held ask at 46.5c (wanted 30.1c; shock breaker pause, headline pause)

## Markets

| Market | State | Fair (band) | Book | Quotes | Position | Cost basis | Buying reserved | Inventory skew | Trend A/B |
| :--- | :--- | ---: | :--- | :--- | :--- | ---: | ---: | ---: | :--- |
| #94839 BTC >= 50000 at 12-31 21:00 UTC (fox 60s VWAP) | reduce | 23.7c (17.1c-31.5c) | 23.9c / 26.6c | ask 3 @ 46.5c (reduce, kept) | 3 YES @ 41.0c | $1.23 | $0.00 | -0.88c (holding YES) | A control (perp -1.16%) |
| #94856 xyz:XYZ100 >= 27440 at 01-06 21:00 UTC (skew) | quote | 32.5c (27.4c-37.7c) | 34.6c / 39.8c | bid 11 @ 27.6c (open, kept), ask 5 @ 39.4c (open, kept) | flat | $0.00 | $6.07 | 0 | A control (perp -0.26%) |
| #94827 ETH >= 1600 at 12-31 21:00 UTC (fox 60s VWAP) | quote | 52.2c (51.3c-53.2c) | 49.9c / 53.6c | bid 6 @ 50.0c (open, kept), ask 7 @ 53.7c (open, kept) | flat | $0.00 | $6.24 | 0 | A control (perp -1.06%) |

- **#94839 model:** perp 49530, sigma 57.1% (realized 47.9%, book-implied 66.4%, realized weight 0.50), half-width 7.2c (width x1.00), fee x2; type crypto daily (fox VWAP); reference **proxy: HL BTC perp mid (Outfox index = 1s VWAP of these perp trades)**, recent-print VWAP gap -6.9 bp (974 prints), 60s averaging in the variance; `perp:BTC|priceDescription:trade-second-vwap-v2 price grid https://outfox.trade/explorer/?perp=BTC|seconds:60|threshold:50000|time:20261231-2100`
- **#94856 model:** perp 27159.5, sigma 17.8% (realized 13.7%, book-implied n/a, realized weight 0.50), half-width 5.1c (width x1.00), fee x2; type stock/index binary; competition score 3.419 (0 bot/two-sided makers); `perp:xyz:XYZ100|priceDescription:the Hyperliquid xyz:XYZ100 perp trade|seconds:90|threshold:27440|time:20270106-2100`
- **#94827 model:** perp 1601.35, sigma 57.3% (realized 49.2%, book-implied 65.3%, realized weight 0.50), half-width 1.5c (width x1.00), fee x2; type crypto daily (fox VWAP); reference **proxy: HL ETH perp mid (Outfox index = 1s VWAP of these perp trades)**, recent-print VWAP gap -8.9 bp (230 prints), 60s averaging in the variance; competition score 2.479 (0 bot/two-sided makers); `perp:ETH|priceDescription:trade-second-vwap-v2 price grid https://outfox.trade/explorer/?perp=ETH|seconds:60|threshold:1600|time:20261231-2100`

## Competition filter (this run)

Not-held markets that passed the other filters, scored on public prints of the last 6h. Skip when the spread is under 2c or 2+ known-bot / two-sided-maker addresses traded.

| Market | Spread | Prints | Known bots | Two-sided makers | Score | Result |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| #87663 HYPE >= 70 at 01-01 21:00 UTC (skew) | 11.2c | 8 | 0 | 0 | 7.467 | ok |
| #94856 xyz:XYZ100 >= 27440 at 01-06 21:00 UTC (skew) | 5.1c | 36 | 0 | 0 | 3.419 | ok |
| #94827 ETH >= 1600 at 12-31 21:00 UTC (fox 60s VWAP) | 3.7c | 4 | 0 | 0 | 2.479 | ok |
| #94859 xyz:SP500 >= 7315 at 01-06 21:00 UTC (skew) | 7.1c | 20 | 0 | 0 | 2.359 | ok |
| #95424 SOL >= 61.315 at 01-01 06:00 UTC (daily) | 7.2c | 20 | 0 | 1 | 2.049 | ok |
| #94828 BTC >= 49500 at 12-31 21:00 UTC (fox 60s VWAP) | 3.6c | 16 | 0 | 1 | 1.459 | ok |
| #91862 xyz:XYZ100 >= 27405 at 01-04 21:00 UTC (skew) | 4.0c | 12 | 0 | 0 | 1.337 | ok |
| #94834 HYPE >= 69 at 12-31 21:00 UTC (fox 60s VWAP) | 3.9c | 2 | 0 | 0 | 1.31 | ok |
| #94831 BTC >= 49000 at 12-31 21:00 UTC (fox 60s VWAP) | 3.8c | 2 | 0 | 0 | 1.253 | ok |
| #86963 BTC >= 50000 at 01-01 08:00 UTC (skew) | 10.1c | 16 | 1 | 1 | 2.244 | competition: 2+ known-bot/two-sided makers |

## Why markets were skipped (this run)

| Reason | Markets |
| :--- | ---: |
| type sports | 178 |
| under 6h to expiry | 86 |
| 24h volume < $200 | 69 |
| type other | 41 |
| type range/scalar | 29 |
| type touch | 27 |
| empty/one-sided book | 12 |
| crypto market not daily | 8 |
| headline tripwire | 1 |
| competition: 2+ known-bot/two-sided makers | 1 |
| shock breaker: pause | 2 |

## Self-grading

- **Fills graded:** 18 of 18 fills (128 shares) have at least one timed markout; timed horizons ok 49, pending 2, missing 3. Markout = PnL per share vs our fill price, from our side, against the later book mid (share-weighted).

| Market type | Side | +10m | +30m | +60m | At settlement |
| :--- | :--- | ---: | ---: | ---: | ---: |
| crypto daily | ask (sold YES / bought NO) | -3.25c (n=2) | -3.44c (n=3) | -3.24c (n=3) | -44.61c (n=3) |
| crypto daily | bid (bought YES) | +0.97c (n=1) | -5.05c (n=2) | -9.19c (n=2) | -23.84c (n=2) |
| crypto daily (fox VWAP) | bid (bought YES) | -11.09c (n=1) | n/a | n/a | n/a |
| stock/index binary | ask (sold YES / bought NO) | +0.74c (n=4) | -2.96c (n=4) | -3.37c (n=4) | +43.23c (n=4) |
| stock/index binary | bid (bought YES) | -3.44c (n=7) | -7.29c (n=8) | -7.74c (n=8) | -34.12c (n=8) |
| **all** |  | -1.67c (n=15) | -5.35c (n=17) | -6.04c (n=17) | -11.58c (n=17) |

- **Calibration:** 38 settled markets scored (model fair and book mid from our last snapshot before expiry); 18 priced markets not settled/scored yet. Lower is better.

| Market type | Settled | Model Brier | Book Brier | Model log loss | Book log loss | Avg hours before expiry |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| crypto binary | 12 | 0.1039 | 0.0864 | 0.3461 | 0.3266 | 11.0 |
| crypto daily | 7 | 0.1527 | 0.1451 | 0.4701 | 0.4564 | 9.3 |
| crypto daily (fox VWAP) | 17 | 0.0941 | 0.1028 | 0.3222 | 0.3493 | 5.7 |
| stock/index binary | 2 | 0.1623 | 0.1512 | 0.4926 | 0.4634 | 6.5 |
| **all** | 38 | 0.1116 | 0.1080 | 0.3660 | 0.3679 | |

- **Trend-tilt A/B test:** on. Group B moves S by 0.5 x the perp's last 30-min return (fair change capped at 3c); group A gets no tilt. Groups are fixed per market by a hash of the outcome id; fills and markets from before the test are not counted.

| Group | Fills (shares) | Avg +30m markout | Settled markets | Model Brier | Book Brier |
| :--- | ---: | ---: | ---: | ---: | ---: |
| A control | 1 (3) | n/a (n=0) | 11 | 0.1825 | 0.1742 |
| B trend tilt | 4 (16) | -3.54c (n=4) | 15 | 0.0583 | 0.0627 |

- **Auto-tuning:** on, gated. Width needs 30 graded fills per type (range 0.8-2, <= 0.1/day); vol blend needs 20 settlements per type (range 0.3-0.7, <= 0.05/day).

| Market type | Width x | Realized-vol weight | Graded fills (gate) | Avg +30m markout | Settlements (gate) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| crypto daily | 1.00 | 0.50 | 5/30 | -4.12c | 6/20 |
| crypto binary | 1.00 | 0.50 | 0/30 | n/a | 10/20 |
| stock/index binary | 1.00 | 0.50 | 12/30 | -5.67c | 2/20 |
| crypto daily (fox VWAP) | 1.00 | 0.50 | 0/30 | n/a | 17/20 |

Tuning changes: none yet.

Today's runs: [2026-12-31.md](2026-12-31.md).
