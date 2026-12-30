# Paper trading summary

Pretend money only: logs from the [tokenized-stock-scanner](https://github.com/Afar88/tokenized-stock-scanner) repo's HIP-4 paper market-maker. Regenerated on every sync by `ci/summary.py`. All times UTC. Not financial advice.

## HIP-4 market maker (paper)

Pretend $30 quoting Hyperliquid HIP-4 outcome markets (public data, no keys, no orders). Source: branch `hip4-data`; reports in [hip4/reports/](hip4/reports/), latest run in [hip4/reports/latest.md](hip4/reports/latest.md).

- **Days covered:** 3 (2026-12-28 to 2026-12-30); started 2026-12-28T23:05 UTC
- **Runs:** 1962 (NO_MARKET 36, OK 1899, PAUSED 27)
- **Quotes posted:** 2887; **fills:** 16 (118 shares); **settlements:** 2
- **Fees paid:** $0.0153
- **PnL:** realized $-8.24 (after fees), unrealized $+0.19
- **Equity:** $21.95 vs $30.00 start ($-8.05, -26.82%)
- **Latest run (2026-12-30 13:11 UTC):** OK, market #93951 SOL >= 60.162 at 12-31 06:00 UTC (daily); #93389 HYPE >= 64 at 12-30 21:00 UTC (fox 60s VWAP); #93362 BTC >= 48000 at 12-30 21:00 UTC (fox 60s VWAP); #93378 HYPE >= 67 at 12-30 21:00 UTC (fox 60s VWAP); #93366 HYPE >= 66 at 12-30 21:00 UTC (fox 60s VWAP), 8 quotes, inventory #93951 7 NO @ 44.3c

| Day | Runs | Quotes | Fills | Settlements | Fees | Realized | Equity at end |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [2026-12-30](hip4/reports/2026-12-30.md) | 965 | 2178 | 3 | 1 | $0.0002 | $-3.06 | $21.95 |
| [2026-12-29](hip4/reports/2026-12-29.md) | 989 | 693 | 13 | 1 | $0.0151 | $-5.17 | $21.99 |
| [2026-12-28](hip4/reports/2026-12-28.md) | 8 | 16 | 0 | 0 | $0.0000 | $+0.00 | $30.00 |

### Self-grading

- **Fills graded:** 16 of 16 (118 shares); timed markouts ok 43, pending 2, missing 3. Markout = PnL per share vs our fill price, from our side, against the later book mid (share-weighted).

| Market type | Side | +10m | +30m | +60m | At settlement |
| :--- | :--- | ---: | ---: | ---: | ---: |
| crypto daily | ask | +3.73c (n=1) | +10.75c (n=1) | +10.35c (n=1) | n/a |
| crypto daily | bid | +0.97c (n=1) | -5.05c (n=2) | -9.19c (n=2) | -31.20c (n=1) |
| stock/index binary | ask | +0.74c (n=4) | -2.96c (n=4) | -3.37c (n=4) | +43.23c (n=4) |
| stock/index binary | bid | -3.44c (n=7) | -7.29c (n=8) | -7.74c (n=8) | -34.12c (n=8) |
| **all** |  | -0.70c (n=13) | -5.46c (n=15) | -6.26c (n=15) | -7.59c (n=13) |

- **Calibration:** 16 settled markets scored; model Brier 0.1323 vs book Brier 0.1254 (log loss 0.4171 vs 0.4060); lower is better.

| Market type | Settled | Model Brier | Book Brier | Model log loss | Book log loss |
| :--- | ---: | ---: | ---: | ---: | ---: |
| crypto binary | 3 | 0.1197 | 0.0419 | 0.3762 | 0.2189 |
| crypto daily | 5 | 0.1582 | 0.1569 | 0.4718 | 0.4732 |
| crypto_fox_vwap | 6 | 0.1069 | 0.1323 | 0.3669 | 0.4244 |
| stock/index binary | 2 | 0.1623 | 0.1512 | 0.4926 | 0.4634 |

- **Auto-tuning (gated):** crypto daily width x1.00, realized-vol weight 0.50; crypto binary width x1.00, realized-vol weight 0.50; stock/index binary width x1.00, realized-vol weight 0.50
  - no tuning changes yet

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
