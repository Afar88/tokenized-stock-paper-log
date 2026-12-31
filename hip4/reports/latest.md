# HIP-4 paper market-maker: latest run

Run 3171 at 2026-12-31 19:12 UTC. **Paper only**: no wallet, no real orders.

- **Status:** OK
- **Markets worked:** 4 of max 8
- **Quotes resting:** 6 (2 new, 4 kept from earlier runs)
- **Fills this run:** none
- **Inventory:** #94827 7 YES @ 47.0c; #94839 3 YES @ 41.0c
- **Equity:** $12.84 vs $30.00 start ($-17.16); cash $11.05, inventory $1.79
- **PnL:** realized $-14.43 (after fees), unrealized $-2.73; fees paid $0.0178
- **Drawdown guard:** ok
- **Trading rules:** on; US regular session open; next macro release NFP 2027-01-08 08:30 ET (crypto/index pause ±30/30 min); shock pauses: none
- **Exit guard:** #94827 exit guard: held ask at 26.1c (wanted 10.1c; headline pause); #94839 exit guard: step-limited ask to 16.5c (wanted 1.6c; previous 19.5c, max step)
- **Headlines:** 4 checked, 0 flagged, pauses active: ETH until 19:32 UTC
- **Notes:** #94839 empty/one-sided book; marked at cost; #94827 headline tripwire: opening quotes paused until 2026-12-31 19:32 UTC; `Ethereum Starts Phasing Out 0x00 Validators Holding 317,300 ETH - The Crypto Times — Ethereum is starting to phase out 0x00 validators holding over 317,000 ETH, which is a major technical event that could impact circulating supply and staking dynamics.`; #94839 empty/one-sided book: no opening quotes or top-ups, reduce only; we leave it once flat; #94827 exit guard: held ask at 26.1c (wanted 10.1c; headline pause); #94839 exit guard: step-limited ask to 16.5c (wanted 1.6c; previous 19.5c, max step)

## Markets

| Market | State | Fair (band) | Book | Quotes | Position | Cost basis | Buying reserved | Inventory skew | Trend A/B |
| :--- | :--- | ---: | :--- | :--- | :--- | ---: | ---: | ---: | :--- |
| #94827 ETH >= 1600 at 12-31 21:00 UTC (fox 60s VWAP) | reduce | 5.4c (1.6c-14.1c) | 5.8c / 10.2c | ask 7 @ 26.1c (reduce, kept) | 7 YES @ 47.0c | $3.29 | $0.00 | -2.05c (holding YES) | A control (perp -0.05%) |
| #94839 BTC >= 50000 at 12-31 21:00 UTC (fox 60s VWAP) | reduce only (bad book) | 0.3c (0.0c-3.1c) | 0.2c / 3.5c | ask 3 @ 16.5c (reduce, kept) | 3 YES @ 41.0c | $1.23 | $0.00 | -0.19c (holding YES) | A control (perp -0.03%) |
| #94856 xyz:XYZ100 >= 27440 at 01-06 21:00 UTC (skew) | quote | 32.6c (27.7c-37.8c) | 32.9c / 38.4c | bid 12 @ 27.1c (open, kept), ask 5 @ 38.3c (open, kept) | flat | $0.00 | $6.34 | 0 | A control (perp +0.04%) |
| #86963 BTC >= 50000 at 01-01 08:00 UTC (skew) | quote | 14.6c (8.1c-23.9c) | 8.8c / 18.2c | bid 16 @ 6.6c (open), ask 2 @ 22.6c (open) | flat | $0.00 | $2.60 | 0 | A control (perp -0.03%) |

- **#94827 model:** perp 1579.45, sigma 56.5% (realized 48.1%, book-implied 64.8%, realized weight 0.50), half-width 6.2c (width x1.00), fee x2; type crypto daily (fox VWAP); reference **proxy: HL ETH perp mid (Outfox index = 1s VWAP of these perp trades)**, recent-print VWAP gap +0.3 bp (61 prints), 60s averaging in the variance; `perp:ETH|priceDescription:trade-second-vwap-v2 price grid https://outfox.trade/explorer/?perp=ETH|seconds:60|threshold:1600|time:20261231-2100`
- **#94839 model:** perp 49127.5, sigma 44.1% (realized 46.1%, book-implied 42.1%, realized weight 0.50), half-width 1.5c (width x1.00), fee x2; type crypto daily (fox VWAP); reference **proxy: HL BTC perp mid (Outfox index = 1s VWAP of these perp trades)**, recent-print VWAP gap +3.8 bp (206 prints), 60s averaging in the variance; `perp:BTC|priceDescription:trade-second-vwap-v2 price grid https://outfox.trade/explorer/?perp=BTC|seconds:60|threshold:50000|time:20261231-2100`
- **#94856 model:** perp 27157.5, sigma 18.3% (realized 13.9%, book-implied 22.8%, realized weight 0.50), half-width 5.1c (width x1.00), fee x2; type stock/index binary; competition score 3.678 (0 bot/two-sided makers); `perp:xyz:XYZ100|priceDescription:the Hyperliquid xyz:XYZ100 perp trade|seconds:90|threshold:27440|time:20270106-2100`
- **#86963 model:** perp 49127.5, sigma 44.1% (realized 46.1%, book-implied 42.1%, realized weight 0.50), half-width 7.9c (width x1.00), fee x2; type crypto binary; competition score 2.686 (1 bot/two-sided makers); `perp:BTC|priceDescription:the Hyperliquid BTC perp trade (weekly)|seconds:90|threshold:50000|time:20270101-0800`

## Competition filter (this run)

Not-held markets that passed the other filters, scored on public prints of the last 6h. Skip when the spread is under 2c or 2+ known-bot / two-sided-maker addresses traded.

| Market | Spread | Prints | Known bots | Two-sided makers | Score | Result |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| #94856 xyz:XYZ100 >= 27440 at 01-06 21:00 UTC (skew) | 5.5c | 36 | 0 | 0 | 3.678 | ok |
| #86963 BTC >= 50000 at 01-01 08:00 UTC (skew) | 9.4c | 14 | 1 | 1 | 2.686 | ok |
| #94859 xyz:SP500 >= 7315 at 01-06 21:00 UTC (skew) | 8.0c | 20 | 0 | 0 | 2.653 | ok |
| #94834 HYPE >= 69 at 12-31 21:00 UTC (fox 60s VWAP) | 3.1c | 12 | 0 | 0 | 2.069 | ok |
| #87798 xyz:CL >= 84 at 01-08 21:00 UTC (skew) | 6.1c | 8 | 0 | 0 | 2.024 | ok |
| #94858 xyz:SP500 >= 7240 at 01-06 21:00 UTC (skew) | 6.0c | 20 | 0 | 0 | 2.012 | ok |
| #87792 xyz:GOLD >= 3750 at 01-08 21:00 UTC (skew) | 6.2c | 8 | 0 | 1 | 1.654 | ok |
| #87663 HYPE >= 70 at 01-01 21:00 UTC (skew) | 9.2c | 2 | 1 | 0 | 1.533 | ok |
| #91862 xyz:XYZ100 >= 27405 at 01-04 21:00 UTC (skew) | 3.8c | 12 | 0 | 0 | 1.255 | ok |
| #94828 BTC >= 49500 at 12-31 21:00 UTC (fox 60s VWAP) | 3.0c | 26 | 0 | 1 | 1.016 | ok |
| #94831 BTC >= 49000 at 12-31 21:00 UTC (fox 60s VWAP) | 3.4c | 20 | 0 | 1 | 0.377 | ok |

## Why markets were skipped (this run)

| Reason | Markets |
| :--- | ---: |
| type sports | 178 |
| under 6h to expiry | 86 |
| 24h volume < $200 | 64 |
| type other | 41 |
| type range/scalar | 29 |
| type touch | 27 |
| empty/one-sided book | 15 |
| crypto market not daily | 11 |
| headline tripwire | 1 |
| held market: empty/one-sided book (reduce only) | 1 |

## Self-grading

- **Fills graded:** 21 of 21 fills (147 shares) have at least one timed markout; timed horizons ok 60, pending 0, missing 3. Markout = PnL per share vs our fill price, from our side, against the later book mid (share-weighted).

| Market type | Side | +10m | +30m | +60m | At settlement |
| :--- | :--- | ---: | ---: | ---: | ---: |
| crypto daily | ask (sold YES / bought NO) | -3.25c (n=2) | -3.44c (n=3) | -3.24c (n=3) | -44.61c (n=3) |
| crypto daily | bid (bought YES) | +0.97c (n=1) | -5.05c (n=2) | -9.19c (n=2) | -23.84c (n=2) |
| crypto daily (fox VWAP) | ask (sold YES / bought NO) | -8.69c (n=1) | -7.01c (n=1) | -10.33c (n=1) | n/a |
| crypto daily (fox VWAP) | bid (bought YES) | -7.26c (n=3) | -9.56c (n=3) | -13.31c (n=3) | n/a |
| stock/index binary | ask (sold YES / bought NO) | +0.74c (n=4) | -2.96c (n=4) | -3.37c (n=4) | +43.23c (n=4) |
| stock/index binary | bid (bought YES) | -3.44c (n=7) | -7.29c (n=8) | -7.74c (n=8) | -34.12c (n=8) |
| **all** |  | -2.53c (n=18) | -5.88c (n=21) | -7.00c (n=21) | -11.58c (n=17) |

- **Calibration:** 38 settled markets scored (model fair and book mid from our last snapshot before expiry); 25 priced markets not settled/scored yet. Lower is better.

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
| A control | 4 (22) | -8.87c (n=4) | 11 | 0.1825 | 0.1742 |
| B trend tilt | 4 (16) | -3.54c (n=4) | 15 | 0.0583 | 0.0627 |

- **Auto-tuning:** on, gated. Width needs 30 graded fills per type (range 0.8-2, <= 0.1/day); vol blend needs 20 settlements per type (range 0.3-0.7, <= 0.05/day).

| Market type | Width x | Realized-vol weight | Graded fills (gate) | Avg +30m markout | Settlements (gate) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| crypto daily | 1.00 | 0.50 | 5/30 | -4.12c | 6/20 |
| crypto binary | 1.00 | 0.50 | 0/30 | n/a | 10/20 |
| stock/index binary | 1.00 | 0.50 | 12/30 | -5.67c | 2/20 |
| crypto daily (fox VWAP) | 1.00 | 0.50 | 4/30 | -8.87c | 17/20 |

Tuning changes: none yet.

Today's runs: [2026-12-31.md](2026-12-31.md).
