# HIP-4 paper market-maker: latest run

Run 4815 at 2027-01-02 11:13 UTC. **Paper only**: no wallet, no real orders.

- **Status:** OK
- **Markets worked:** 3 of max 8
- **Quotes resting:** 6 (3 new, 3 kept from earlier runs)
- **Fills this run:** none
- **Inventory:** flat
- **Equity:** $15.85 vs $30.00 start ($-14.15); cash $15.85, inventory $0.00
- **PnL:** realized $-14.15 (after fees), unrealized $+0.00; fees paid $0.0234
- **Drawdown guard:** ok
- **Trading rules:** on; US regular session closed (weekend); next macro release NFP 2027-01-08 08:30 ET (crypto/index pause ±30/30 min); shock pauses: none
- **Headlines:** 1 checked, 0 flagged, pauses active: none

## Markets

| Market | State | Fair (band) | Book | Quotes | Position | Cost basis | Buying reserved | Inventory skew | Trend A/B |
| :--- | :--- | ---: | :--- | :--- | :--- | ---: | ---: | ---: | :--- |
| #97774 ETH >= 1560 at 01-02 21:00 UTC (fox 60s VWAP) | quote | 11.7c (5.8c-21.1c) | 11.3c / 15.2c | bid 69 @ 4.4c (open, kept), ask 4 @ 19.9c (open, kept) | flat | $0.00 | $6.24 | 0 | B tilt +0.48c (perp +0.09%) |
| #98369 ETH >= 1525.7 at 01-03 06:00 UTC (daily) | quote | 51.6c (50.9c-52.2c) | 48.2c / 53.8c | ask 7 @ 54.1c (open, kept), bid 7 @ 48.3c (open) | flat | $0.00 | $6.60 | 0 | B tilt +0.71c (perp +0.09%) |
| #98373 SOL >= 57.39 at 01-03 06:00 UTC (daily) | quote | 58.0c (55.0c-60.9c) | 54.0c / 63.6c | bid 2 @ 54.1c (open), ask 3 @ 63.5c (open) | flat | $0.00 | $2.18 | 0 | A control (perp +0.15%) |

- **#97774 model:** perp 1527.05, sigma 52.9% (realized 49.7%, book-implied 57.8%, realized weight 0.60), half-width 7.7c (width x1.00), fee x2; type crypto daily (fox VWAP); reference **proxy: HL ETH perp mid (Outfox index = 1s VWAP of these perp trades)**, recent-print VWAP gap +0.4 bp (40 prints), 60s averaging in the variance; competition score 3.926 (0 bot/two-sided makers); `perp:ETH|priceDescription:trade-second-vwap-v2 price grid https://outfox.trade/explorer/?perp=ETH|seconds:60|threshold:1560|time:20270102-2100`
- **#98369 model:** perp 1527.05, sigma 53.7% (realized 49.7%, book-implied 57.8%, realized weight 0.50), half-width 2.2c (width x1.00), fee x1; type crypto daily; competition score 3.723 (0 bot/two-sided makers); `class:priceBinary|underlying:ETH|expiry:20270103-0600|targetPrice:1525.7|period:1d`
- **#98373 model:** perp 57.6905, sigma 52.5% (realized 56.6%, book-implied 48.3%, realized weight 0.50), half-width 3.8c (width x1.00), fee x1; type crypto daily; competition score 3.175 (0 bot/two-sided makers); `class:priceBinary|underlying:SOL|expiry:20270103-0600|targetPrice:57.39|period:1d`

## Competition filter (this run)

Not-held markets that passed the other filters, scored on public prints of the last 6h. Skip when the spread is under 2c or 2+ known-bot / two-sided-maker addresses traded.

| Market | Spread | Prints | Known bots | Two-sided makers | Score | Result |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| #87788 xyz:ANT >= 155 at 01-08 21:00 UTC (skew) | 15.5c | 2 | 0 | 0 | 5 | ok |
| #97774 ETH >= 1560 at 01-02 21:00 UTC (fox 60s VWAP) | 3.9c | 10 | 0 | 0 | 3.926 | ok |
| #98369 ETH >= 1525.7 at 01-03 06:00 UTC (daily) | 5.6c | 16 | 0 | 0 | 3.723 | ok |
| #98373 SOL >= 57.39 at 01-03 06:00 UTC (daily) | 9.5c | 4 | 0 | 0 | 3.175 | ok |
| #97784 ETH >= 1520 at 01-02 21:00 UTC (fox 60s VWAP) | 4.5c | 4 | 0 | 0 | 3.005 | ok |
| #97792 BTC >= 47000 at 01-02 21:00 UTC (fox 60s VWAP) | 2.9c | 4 | 0 | 0 | 1.953 | ok |
| #97789 BTC >= 47500 at 01-02 21:00 UTC (fox 60s VWAP) | 3.2c | 6 | 0 | 1 | 1.286 | ok |
| #98366 BTC >= 46853 at 01-03 06:00 UTC (daily) | 2.7c | 20 | 0 | 1 | 0.903 | ok |
| #97835 BTC >= 47000 at 01-02 21:00 UTC (out) | 2.6c | 20 | 1 | 1 | 0.659 | ok |
| #97832 BTC >= 47500 at 01-02 21:00 UTC (out) | 2.8c | 20 | 1 | 1 | 0.619 | ok |
| #97834 BTC >= 48000 at 01-02 21:00 UTC (out) | 2.1c | 20 | 1 | 1 | 0.514 | ok |
| #97788 BTC >= 48000 at 01-02 21:00 UTC (fox 60s VWAP) | 3.5c | 0 | 0 | 0 | 0 | ok |

## Why markets were skipped (this run)

| Reason | Markets |
| :--- | ---: |
| type sports | 224 |
| 24h volume < $200 | 127 |
| type other | 51 |
| type touch | 30 |
| type range/scalar | 29 |
| same-day stock/index/commodity strike | 22 |
| empty/one-sided book | 14 |
| under 6h to expiry | 9 |
| spread over 30c | 4 |
| US hours: weekend | 1 |

## Self-grading

- **Fills graded:** 22 of 22 fills (155 shares) have at least one timed markout; timed horizons ok 63, pending 0, missing 3. Markout = PnL per share vs our fill price, from our side, against the later book mid (share-weighted).

| Market type | Side | +10m | +30m | +60m | At settlement |
| :--- | :--- | ---: | ---: | ---: | ---: |
| crypto daily | ask (sold YES / bought NO) | -2.24c (n=3) | -4.46c (n=4) | -3.47c (n=4) | -8.18c (n=4) |
| crypto daily | bid (bought YES) | +0.97c (n=1) | -5.05c (n=2) | -9.19c (n=2) | -23.84c (n=2) |
| crypto daily (fox VWAP) | ask (sold YES / bought NO) | -8.69c (n=1) | -7.01c (n=1) | -10.33c (n=1) | -46.86c (n=1) |
| crypto daily (fox VWAP) | bid (bought YES) | -7.26c (n=3) | -9.56c (n=3) | -13.31c (n=3) | -10.32c (n=3) |
| stock/index binary | ask (sold YES / bought NO) | +0.74c (n=4) | -2.96c (n=4) | -3.37c (n=4) | +43.23c (n=4) |
| stock/index binary | bid (bought YES) | -3.44c (n=7) | -7.29c (n=8) | -7.74c (n=8) | -34.12c (n=8) |
| **all** |  | -2.40c (n=19) | -5.90c (n=22) | -6.84c (n=22) | -9.11c (n=22) |

- **Calibration:** 76 settled markets scored (model fair and book mid from our last snapshot before expiry); 21 priced markets not settled/scored yet. Lower is better.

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
| A control | 5 (30) | -8.20c (n=5) | 33 | 0.1645 | 0.1748 |
| B trend tilt | 4 (16) | -3.54c (n=4) | 31 | 0.1070 | 0.1177 |

- **Auto-tuning:** on, gated. Width needs 30 graded fills per type (range 0.8-2, <= 0.1/day); vol blend needs 20 settlements per type (range 0.3-0.7, <= 0.05/day).

| Market type | Width x | Realized-vol weight | Graded fills (gate) | Avg +30m markout | Settlements (gate) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| crypto daily | 1.00 | 0.50 | 6/30 | -4.65c | 12/20 |
| crypto binary | 1.00 | 0.60 | 0/30 | n/a | 21/20 |
| stock/index binary | 1.00 | 0.50 | 12/30 | -5.67c | 2/20 |
| crypto daily (fox VWAP) | 1.00 | 0.60 | 4/30 | -8.87c | 38/20 |

Tuning changes (latest 10):
- 01-02 00:03 UTC crypto binary vol_w 0.55 -> 0.6: realized-vol fair Brier 0.1455 beats book-implied 0.1652 over 20 settlements: more realized
- 01-01 21:18 UTC crypto binary vol_w 0.5 -> 0.55: realized-vol fair Brier 0.1455 beats book-implied 0.1652 over 20 settlements: more realized
- 01-01 00:02 UTC crypto daily (fox VWAP) vol_w 0.55 -> 0.6: realized-vol fair Brier 0.0619 beats book-implied 0.0721 over 27 settlements: more realized
- 12-31 21:02 UTC crypto daily (fox VWAP) vol_w 0.5 -> 0.55: realized-vol fair Brier 0.0664 beats book-implied 0.0764 over 25 settlements: more realized

Today's runs: [2027-01-02.md](2027-01-02.md).
