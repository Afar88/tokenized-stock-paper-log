# HIP-4 paper market-maker: latest run

Run 3040 at 2026-12-31 18:12 UTC. **Paper only**: no wallet, no real orders.

- **Status:** OK
- **Markets worked:** 4 of max 8
- **Quotes resting:** 6 (0 new, 6 kept from earlier runs)
- **Fills this run:** none
- **Inventory:** #94827 7 YES @ 47.0c; #94839 3 YES @ 41.0c
- **Equity:** $12.34 vs $30.00 start ($-17.66); cash $11.05, inventory $1.29
- **PnL:** realized $-14.43 (after fees), unrealized $-3.23; fees paid $0.0178
- **Drawdown guard:** ok
- **Trading rules:** on; US regular session open; next macro release NFP 2027-01-08 08:30 ET (crypto/index pause ±30/30 min); shock pauses: #94839 until 18:25 UTC (book spread 6.2c is 2.1x its recent median)
- **Exit guard:** #94827 exit guard: step-limited ask to 29.1c (wanted 18.2c; previous 32.1c, max step); #94839 exit guard: held ask at 34.5c (wanted 8.2c; shock breaker pause)
- **Headlines:** 5 checked, 0 flagged, pauses active: none
- **Notes:** #94839 shock breaker until 18:25 UTC (book spread 6.2c is 2.1x its recent median): closing quotes only; #94827 exit guard: step-limited ask to 29.1c (wanted 18.2c; previous 32.1c, max step); #94839 exit guard: held ask at 34.5c (wanted 8.2c; shock breaker pause)

## Markets

| Market | State | Fair (band) | Book | Quotes | Position | Cost basis | Buying reserved | Inventory skew | Trend A/B |
| :--- | :--- | ---: | :--- | :--- | :--- | ---: | ---: | ---: | :--- |
| #94827 ETH >= 1600 at 12-31 21:00 UTC (fox 60s VWAP) | reduce | 12.9c (6.6c-22.4c) | 13.8c / 18.3c | ask 7 @ 29.1c (reduce, kept) | 7 YES @ 47.0c | $3.29 | $0.00 | -2.60c (holding YES) | A control (perp -0.10%) |
| #94839 BTC >= 50000 at 12-31 21:00 UTC (fox 60s VWAP) | reduce | 3.6c (0.8c-11.4c) | 3.7c / 7.5c | ask 3 @ 34.5c (reduce, kept) | 3 YES @ 41.0c | $1.23 | $0.00 | -0.65c (holding YES) | A control (perp -0.21%) |
| #87663 HYPE >= 70 at 01-01 21:00 UTC (skew) | quote | 45.3c (44.2c-46.2c) | 35.4c / 48.6c | bid 3 @ 35.5c (open, kept), ask 7 @ 50.8c (open, kept) | flat | $0.00 | $4.51 | 0 | A control (perp +0.37%) |
| #94856 xyz:XYZ100 >= 27440 at 01-06 21:00 UTC (skew) | quote | 27.5c (21.4c-34.1c) | 28.3c / 32.9c | bid 15 @ 21.4c (open, kept), ask 5 @ 34.4c (open, kept) | flat | $0.00 | $6.49 | 0 | A control (perp +0.11%) |

- **#94827 model:** perp 1581.95, sigma 56.5% (realized 48.5%, book-implied 64.6%, realized weight 0.50), half-width 7.9c (width x1.00), fee x2; type crypto daily (fox VWAP); reference **proxy: HL ETH perp mid (Outfox index = 1s VWAP of these perp trades)**, recent-print VWAP gap -0.3 bp (75 prints), 60s averaging in the variance; `perp:ETH|priceDescription:trade-second-vwap-v2 price grid https://outfox.trade/explorer/?perp=ETH|seconds:60|threshold:1600|time:20261231-2100`
- **#94839 model:** perp 49144.5, sigma 53.8% (realized 46.3%, book-implied 61.3%, realized weight 0.50), half-width 5.3c (width x1.00), fee x2; type crypto daily (fox VWAP); reference **proxy: HL BTC perp mid (Outfox index = 1s VWAP of these perp trades)**, recent-print VWAP gap +2.7 bp (216 prints), 60s averaging in the variance; `perp:BTC|priceDescription:trade-second-vwap-v2 price grid https://outfox.trade/explorer/?perp=BTC|seconds:60|threshold:50000|time:20261231-2100`
- **#87663 model:** perp 69.7335, sigma 70.6% (realized 61.3%, book-implied 79.9%, realized weight 0.50), half-width 5.3c (width x1.00), fee x2; type crypto binary; competition score 4.4 (0 bot/two-sided makers); `perp:HYPE|priceDescription:the Hyperliquid HYPE perp trade|seconds:90|threshold:70|time:20270101-2100`
- **#94856 model:** perp 27069.5, sigma 17.9% (realized 13.8%, book-implied 21.3%, realized weight 0.50), half-width 6.4c (width x1.00), fee x2; type stock/index binary; competition score 3.119 (0 bot/two-sided makers); `perp:xyz:XYZ100|priceDescription:the Hyperliquid xyz:XYZ100 perp trade|seconds:90|threshold:27440|time:20270106-2100`

## Competition filter (this run)

Not-held markets that passed the other filters, scored on public prints of the last 6h. Skip when the spread is under 2c or 2+ known-bot / two-sided-maker addresses traded.

| Market | Spread | Prints | Known bots | Two-sided makers | Score | Result |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| #87663 HYPE >= 70 at 01-01 21:00 UTC (skew) | 13.2c | 2 | 0 | 0 | 4.4 | ok |
| #94856 xyz:XYZ100 >= 27440 at 01-06 21:00 UTC (skew) | 4.7c | 36 | 0 | 0 | 3.119 | ok |
| #86963 BTC >= 50000 at 01-01 08:00 UTC (skew) | 10.1c | 16 | 1 | 1 | 2.886 | ok |
| #94859 xyz:SP500 >= 7315 at 01-06 21:00 UTC (skew) | 8.2c | 20 | 0 | 0 | 2.721 | ok |
| #94858 xyz:SP500 >= 7240 at 01-06 21:00 UTC (skew) | 6.2c | 20 | 0 | 0 | 2.078 | ok |
| #87792 xyz:GOLD >= 3750 at 01-08 21:00 UTC (skew) | 5.9c | 6 | 0 | 0 | 1.954 | ok |
| #91862 xyz:XYZ100 >= 27405 at 01-04 21:00 UTC (skew) | 3.7c | 12 | 0 | 0 | 1.249 | ok |
| #94828 BTC >= 49500 at 12-31 21:00 UTC (fox 60s VWAP) | 3.0c | 20 | 0 | 1 | 1.007 | ok |
| #94831 BTC >= 49000 at 12-31 21:00 UTC (fox 60s VWAP) | 4.3c | 20 | 0 | 1 | 0.956 | ok |
| #94834 HYPE >= 69 at 12-31 21:00 UTC (fox 60s VWAP) | 3.5c | 14 | 0 | 1 | 0.784 | ok |

## Why markets were skipped (this run)

| Reason | Markets |
| :--- | ---: |
| type sports | 178 |
| under 6h to expiry | 86 |
| 24h volume < $200 | 67 |
| type other | 41 |
| type range/scalar | 29 |
| type touch | 27 |
| empty/one-sided book | 15 |
| crypto market not daily | 8 |

## Self-grading

- **Fills graded:** 21 of 21 fills (147 shares) have at least one timed markout; timed horizons ok 56, pending 4, missing 3. Markout = PnL per share vs our fill price, from our side, against the later book mid (share-weighted).

| Market type | Side | +10m | +30m | +60m | At settlement |
| :--- | :--- | ---: | ---: | ---: | ---: |
| crypto daily | ask (sold YES / bought NO) | -3.25c (n=2) | -3.44c (n=3) | -3.24c (n=3) | -44.61c (n=3) |
| crypto daily | bid (bought YES) | +0.97c (n=1) | -5.05c (n=2) | -9.19c (n=2) | -23.84c (n=2) |
| crypto daily (fox VWAP) | ask (sold YES / bought NO) | -8.69c (n=1) | n/a | n/a | n/a |
| crypto daily (fox VWAP) | bid (bought YES) | -7.26c (n=3) | -20.06c (n=2) | -28.05c (n=2) | n/a |
| stock/index binary | ask (sold YES / bought NO) | +0.74c (n=4) | -2.96c (n=4) | -3.37c (n=4) | +43.23c (n=4) |
| stock/index binary | bid (bought YES) | -3.44c (n=7) | -7.29c (n=8) | -7.74c (n=8) | -34.12c (n=8) |
| **all** |  | -2.53c (n=18) | -6.44c (n=19) | -7.67c (n=19) | -11.58c (n=17) |

- **Calibration:** 38 settled markets scored (model fair and book mid from our last snapshot before expiry); 24 priced markets not settled/scored yet. Lower is better.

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
| A control | 4 (22) | -20.06c (n=2) | 11 | 0.1825 | 0.1742 |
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
