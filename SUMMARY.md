# Paper trading summary

Pretend money only: logs from the [tokenized-stock-scanner](https://github.com/Afar88/tokenized-stock-scanner) repo's HIP-4 paper market-maker. Regenerated on every sync by `ci/summary.py`. All times UTC. Not financial advice.

## HIP-4 market maker (paper)

Pretend $30 quoting Hyperliquid HIP-4 outcome markets (public data, no keys, no orders). Source: branch `hip4-data`; reports in [hip4/reports/](hip4/reports/), latest run in [hip4/reports/latest.md](hip4/reports/latest.md).

- **Days covered:** 6 (2026-12-28 to 2027-01-02); started 2026-12-28T23:05 UTC
- **Runs:** 4706 (NO_MARKET 49, OK 4145, PAUSED 512)
- **Quotes posted:** 7433; **fills:** 22 (155 shares); **settlements:** 6
- **Fees paid:** $0.0178
- **PnL:** realized $-18.95 (after fees), unrealized $+0.00
- **Equity:** $11.05 vs $30.00 start ($-18.95, -63.18%)
- **Latest run (2027-01-02 03:13 UTC):** PAUSED, market none, 0 quotes, inventory #96901 8 NO @ 39.9c

| Day | Runs | Quotes | Fills | Settlements | Fees | Realized | Equity at end |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [2027-01-02](hip4/reports/2027-01-02.md) | 39 | 0 | 0 | 0 | $0.0000 | $+0.00 | $11.05 |
| [2027-01-01](hip4/reports/2027-01-01.md) | 958 | 1360 | 1 | 0 | $0.0000 | $+0.00 | $11.05 |
| [2026-12-31](hip4/reports/2026-12-31.md) | 1366 | 2345 | 4 | 4 | $0.0026 | $-10.72 | $11.05 |
| [2026-12-30](hip4/reports/2026-12-30.md) | 1346 | 3019 | 4 | 1 | $0.0002 | $-3.06 | $18.12 |
| [2026-12-29](hip4/reports/2026-12-29.md) | 989 | 693 | 13 | 1 | $0.0151 | $-5.17 | $21.99 |
| [2026-12-28](hip4/reports/2026-12-28.md) | 8 | 16 | 0 | 0 | $0.0000 | $+0.00 | $30.00 |

### Self-grading

- **Fills graded:** 22 of 22 (155 shares); timed markouts ok 63, pending 0, missing 3. Markout = PnL per share vs our fill price, from our side, against the later book mid (share-weighted).

| Market type | Side | +10m | +30m | +60m | At settlement |
| :--- | :--- | ---: | ---: | ---: | ---: |
| crypto daily | ask | -2.24c (n=3) | -4.46c (n=4) | -3.47c (n=4) | -44.61c (n=3) |
| crypto daily | bid | +0.97c (n=1) | -5.05c (n=2) | -9.19c (n=2) | -23.84c (n=2) |
| crypto_fox_vwap | ask | -8.69c (n=1) | -7.01c (n=1) | -10.33c (n=1) | -46.86c (n=1) |
| crypto_fox_vwap | bid | -7.26c (n=3) | -9.56c (n=3) | -13.31c (n=3) | -10.32c (n=3) |
| stock/index binary | ask | +0.74c (n=4) | -2.96c (n=4) | -3.37c (n=4) | +43.23c (n=4) |
| stock/index binary | bid | -3.44c (n=7) | -7.29c (n=8) | -7.74c (n=8) | -34.12c (n=8) |
| **all** |  | -2.40c (n=19) | -5.90c (n=22) | -6.84c (n=22) | -12.88c (n=21) |

- **Calibration:** 72 settled markets scored; model Brier 0.1164 vs book Brier 0.1236 (log loss 0.3732 vs 0.4019); lower is better.

| Market type | Settled | Model Brier | Book Brier | Model log loss | Book log loss |
| :--- | ---: | ---: | ---: | ---: | ---: |
| crypto binary | 22 | 0.1590 | 0.1537 | 0.4799 | 0.4840 |
| crypto daily | 10 | 0.1102 | 0.1059 | 0.3625 | 0.3582 |
| crypto_fox_vwap | 38 | 0.0909 | 0.1095 | 0.3079 | 0.3626 |
| stock/index binary | 2 | 0.1623 | 0.1512 | 0.4926 | 0.4634 |

- **Auto-tuning (gated):** crypto daily width x1.00, realized-vol weight 0.50; crypto binary width x1.00, realized-vol weight 0.60; stock/index binary width x1.00, realized-vol weight 0.50
  - 2027-01-02 crypto binary vol_w 0.55 -> 0.6: realized-vol fair Brier 0.1455 beats book-implied 0.1652 over 20 settlements: more realized
  - 2027-01-01 crypto binary vol_w 0.5 -> 0.55: realized-vol fair Brier 0.1455 beats book-implied 0.1652 over 20 settlements: more realized
  - 2027-01-01 crypto_fox_vwap vol_w 0.55 -> 0.6: realized-vol fair Brier 0.0619 beats book-implied 0.0721 over 27 settlements: more realized
  - 2026-12-31 crypto_fox_vwap vol_w 0.5 -> 0.55: realized-vol fair Brier 0.0664 beats book-implied 0.0764 over 25 settlements: more realized

## Archived: tokenized-stock paper bot (retired 2026-12-28)

No longer synced. The stock bot was retired on 2026-12-28; its code is in the scanner repo's git history and its last state on its `paper-data` branch. The figures below are frozen from `reports/` and `db/paper_trades.db` in this repo.

### Totals

- **Days covered:** 1 (2026-12-28 to 2026-12-28)
- **Total runs logged:** 6
- **Runs by status:** OK 6, NO_DATA 0, ERROR 0
- **Paper entries opened:** 0; positions closed: 0
- **Open positions (latest run, 2026-12-28 22:52 UTC):** 0
- **Cumulative paper PnL:** $+0.00 (realized $+0.00, unrealized $+0.00)
- **Best executable net edge seen:** +0.069% on MRVLc xyz:MRVL (2026-12-28 21:51 UTC); the gap mode's entry threshold is +0.15% (the bot ran in funding-carry mode from 2026-12-28 and in maker mode since 2026-12-29)
- **Ledger snapshot (`db/paper_trades.db`):** 0 positions ever opened, 0 open, 0 closed, realized $+0.00, unrealized $+0.00, win rate n/a

### Maker book (from the ledger snapshot)

- **Realized net:** $+0.00 = short PnL $+0.00 + token PnL $+0.00 - fees $+0.00 - gas $+0.00 + funding $+0.00 (no round trips yet)
- **Realized APR on capital:** +0.00% on $7,500 since 2026-12-28T22:30 UTC (open inventory is in `reports/latest.md`)
- **Quotes:** asks filled 0/0, closing bids filled 0/0; 0 round trips, 0 open, 0 taker entries; average adverse selection n/a (fair at hedge vs our ask)
- Paper fills are conservative (HL 1m candles must trade through a quote by a tick before the next run; hedge at the next run's executable quote). A real maker bot re-quotes within seconds.

### Per day

| Day | Mode | Runs | OK | NO_DATA | ERROR | Opened | Closed | Best net | Best route | Open at end | PnL at end | Strategy net | Strategy APR |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- | ---: | ---: | ---: | ---: |
| [2026-12-28](reports/2026-12-28.md) | maker | 6 | 6 | 0 | 0 | 0 | 0 | +0.069% | MRVLc xyz:MRVL | 0 | $+0.00 | $+0.00 | n/a |

Last stock-bot run in full: [reports/latest.md](reports/latest.md).
