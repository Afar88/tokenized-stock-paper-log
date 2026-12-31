# HIP-4 paper market-maker: latest run

Run 2893 at 2026-12-31 17:12 UTC. **Paper only**: no wallet, no real orders.

- **Status:** OK
- **Markets worked:** 5 of max 8
- **Quotes resting:** 8 (6 new, 2 kept from earlier runs)
- **Fills this run:** none
- **Inventory:** #94827 7 YES @ 47.0c; #94839 3 YES @ 41.0c
- **Equity:** $12.66 vs $30.00 start ($-17.34); cash $10.99, inventory $1.67
- **PnL:** realized $-14.49 (after fees), unrealized $-2.85; fees paid $0.0153
- **Drawdown guard:** ok
- **Trading rules:** on; US regular session open; next macro release NFP 2027-01-08 08:30 ET (crypto/index pause ±30/30 min); shock pauses: none
- **Exit guard:** #94827 exit guard: step-limited ask to 44.1c (wanted 23.0c; previous 47.1c, max step); #94839 exit guard: step-limited ask to 43.5c (wanted 10.0c; previous 46.5c, max step)
- **Headlines:** 10 checked, 0 flagged, pauses active: none
- **Notes:** #94827 exit guard: step-limited ask to 44.1c (wanted 23.0c; previous 47.1c, max step); #94839 exit guard: step-limited ask to 43.5c (wanted 10.0c; previous 46.5c, max step)

## Markets

| Market | State | Fair (band) | Book | Quotes | Position | Cost basis | Buying reserved | Inventory skew | Trend A/B |
| :--- | :--- | ---: | :--- | :--- | :--- | ---: | ---: | ---: | :--- |
| #94827 ETH >= 1600 at 12-31 21:00 UTC (fox 60s VWAP) | reduce | 17.7c (10.9c-26.7c) | 19.1c / 22.9c | ask 7 @ 44.1c (reduce, kept) | 7 YES @ 47.0c | $3.29 | $0.00 | -2.59c (holding YES) | A control (perp -0.19%) |
| #94839 BTC >= 50000 at 12-31 21:00 UTC (fox 60s VWAP) | reduce | 4.8c (1.3c-13.2c) | 4.8c / 8.5c | ask 3 @ 43.5c (reduce, kept) | 3 YES @ 41.0c | $1.23 | $0.00 | -0.73c (holding YES) | A control (perp -0.28%) |
| #94856 xyz:XYZ100 >= 27440 at 01-06 21:00 UTC (skew) | quote | 30.1c (24.6c-36.1c) | 30.7c / 36.2c | bid 13 @ 24.3c (open), ask 5 @ 36.1c (open) | flat | $0.00 | $6.36 | 0 | A control (perp -0.02%) |
| #87663 HYPE >= 70 at 01-01 21:00 UTC (skew) | quote | 42.3c (40.3c-44.2c) | 33.6c / 43.8c | bid 3 @ 33.7c (open), ask 2 @ 46.5c (open) | flat | $0.00 | $2.08 | 0 | A control (perp -0.10%) |
| #86963 BTC >= 50000 at 01-01 08:00 UTC (skew) | quote | 19.7c (13.0c-28.2c) | 10.8c / 20.4c | bid 10 @ 10.9c (open), ask 2 @ 27.4c (open) | flat | $0.00 | $2.54 | 0 | A control (perp -0.28%) |

- **#94827 model:** perp 1582.05, sigma 59.0% (realized 50.0%, book-implied 68.0%, realized weight 0.50), half-width 7.9c (width x1.00), fee x2; type crypto daily (fox VWAP); reference **proxy: HL ETH perp mid (Outfox index = 1s VWAP of these perp trades)**, recent-print VWAP gap -4.4 bp (138 prints), 60s averaging in the variance; `perp:ETH|priceDescription:trade-second-vwap-v2 price grid https://outfox.trade/explorer/?perp=ETH|seconds:60|threshold:1600|time:20261231-2100`
- **#94839 model:** perp 49072.5, sigma 54.2% (realized 48.2%, book-implied 60.2%, realized weight 0.50), half-width 5.9c (width x1.00), fee x2; type crypto daily (fox VWAP); reference **proxy: HL BTC perp mid (Outfox index = 1s VWAP of these perp trades)**, recent-print VWAP gap -2.4 bp (354 prints), 60s averaging in the variance; `perp:BTC|priceDescription:trade-second-vwap-v2 price grid https://outfox.trade/explorer/?perp=BTC|seconds:60|threshold:50000|time:20261231-2100`
- **#94856 model:** perp 27116.5, sigma 17.9% (realized 13.8%, book-implied 22.1%, realized weight 0.50), half-width 5.7c (width x1.00), fee x2; type stock/index binary; competition score 3.629 (0 bot/two-sided makers); `perp:xyz:XYZ100|priceDescription:the Hyperliquid xyz:XYZ100 perp trade|seconds:90|threshold:27440|time:20270106-2100`
- **#87663 model:** perp 69.5175, sigma 70.7% (realized 61.7%, book-implied 79.7%, realized weight 0.50), half-width 4.1c (width x1.00), fee x2; type crypto binary; competition score 3.4 (0 bot/two-sided makers); `perp:HYPE|priceDescription:the Hyperliquid HYPE perp trade|seconds:90|threshold:70|time:20270101-2100`
- **#86963 model:** perp 49072.5, sigma 54.2% (realized 48.2%, book-implied 60.2%, realized weight 0.50), half-width 7.6c (width x1.00), fee x2; type crypto binary; competition score 3.2 (1 bot/two-sided makers); `perp:BTC|priceDescription:the Hyperliquid BTC perp trade (weekly)|seconds:90|threshold:50000|time:20270101-0800`

## Competition filter (this run)

Not-held markets that passed the other filters, scored on public prints of the last 6h. Skip when the spread is under 2c or 2+ known-bot / two-sided-maker addresses traded.

| Market | Spread | Prints | Known bots | Two-sided makers | Score | Result |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| #94856 xyz:XYZ100 >= 27440 at 01-06 21:00 UTC (skew) | 5.4c | 36 | 0 | 0 | 3.629 | ok |
| #87663 HYPE >= 70 at 01-01 21:00 UTC (skew) | 10.2c | 2 | 0 | 0 | 3.4 | ok |
| #86963 BTC >= 50000 at 01-01 08:00 UTC (skew) | 9.6c | 14 | 1 | 0 | 3.2 | ok |
| #94859 xyz:SP500 >= 7315 at 01-06 21:00 UTC (skew) | 7.4c | 66 | 0 | 0 | 2.455 | ok |
| #94824 BTC >= 48500 at 12-31 21:00 UTC (fox 60s VWAP) | 3.2c | 4 | 0 | 0 | 2.155 | ok |
| #91862 xyz:XYZ100 >= 27405 at 01-04 21:00 UTC (skew) | 4.2c | 12 | 0 | 0 | 1.384 | ok |
| #94831 BTC >= 49000 at 12-31 21:00 UTC (fox 60s VWAP) | 3.3c | 16 | 0 | 1 | 1.094 | ok |
| #94821 ETH >= 1560 at 12-31 21:00 UTC (fox 60s VWAP) | 4.5c | 6 | 0 | 1 | 1.009 | ok |
| #94828 BTC >= 49500 at 12-31 21:00 UTC (fox 60s VWAP) | 3.0c | 20 | 0 | 1 | 0.993 | ok |
| #94834 HYPE >= 69 at 12-31 21:00 UTC (fox 60s VWAP) | 4.2c | 6 | 0 | 1 | 0.469 | ok |

## Why markets were skipped (this run)

| Reason | Markets |
| :--- | ---: |
| type sports | 178 |
| under 6h to expiry | 86 |
| 24h volume < $200 | 68 |
| type other | 41 |
| type range/scalar | 29 |
| type touch | 27 |
| empty/one-sided book | 12 |
| crypto market not daily | 8 |

## Self-grading

- **Fills graded:** 19 of 19 fills (135 shares) have at least one timed markout; timed horizons ok 53, pending 1, missing 3. Markout = PnL per share vs our fill price, from our side, against the later book mid (share-weighted).

| Market type | Side | +10m | +30m | +60m | At settlement |
| :--- | :--- | ---: | ---: | ---: | ---: |
| crypto daily | ask (sold YES / bought NO) | -3.25c (n=2) | -3.44c (n=3) | -3.24c (n=3) | -44.61c (n=3) |
| crypto daily | bid (bought YES) | +0.97c (n=1) | -5.05c (n=2) | -9.19c (n=2) | -23.84c (n=2) |
| crypto daily (fox VWAP) | bid (bought YES) | -17.39c (n=2) | -20.06c (n=2) | -34.86c (n=1) | n/a |
| stock/index binary | ask (sold YES / bought NO) | +0.74c (n=4) | -2.96c (n=4) | -3.37c (n=4) | +43.23c (n=4) |
| stock/index binary | bid (bought YES) | -3.44c (n=7) | -7.29c (n=8) | -7.74c (n=8) | -34.12c (n=8) |
| **all** |  | -2.87c (n=16) | -6.44c (n=19) | -6.71c (n=18) | -11.58c (n=17) |

- **Calibration:** 38 settled markets scored (model fair and book mid from our last snapshot before expiry); 22 priced markets not settled/scored yet. Lower is better.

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
| A control | 2 (10) | -20.06c (n=2) | 11 | 0.1825 | 0.1742 |
| B trend tilt | 4 (16) | -3.54c (n=4) | 15 | 0.0583 | 0.0627 |

- **Auto-tuning:** on, gated. Width needs 30 graded fills per type (range 0.8-2, <= 0.1/day); vol blend needs 20 settlements per type (range 0.3-0.7, <= 0.05/day).

| Market type | Width x | Realized-vol weight | Graded fills (gate) | Avg +30m markout | Settlements (gate) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| crypto daily | 1.00 | 0.50 | 5/30 | -4.12c | 6/20 |
| crypto binary | 1.00 | 0.50 | 0/30 | n/a | 10/20 |
| stock/index binary | 1.00 | 0.50 | 12/30 | -5.67c | 2/20 |
| crypto daily (fox VWAP) | 1.00 | 0.50 | 2/30 | -20.06c | 17/20 |

Tuning changes: none yet.

Today's runs: [2026-12-31.md](2026-12-31.md).
