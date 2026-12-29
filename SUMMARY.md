# Paper trading summary

Pretend money only: logs from the [tokenized-stock-scanner](https://github.com/Afar88/tokenized-stock-scanner) repo's HIP-4 paper market-maker. Regenerated on every sync by `ci/summary.py`. All times UTC. Not financial advice.

## HIP-4 market maker (paper)

Pretend $30 quoting Hyperliquid HIP-4 outcome markets (public data, no keys, no orders). Source: branch `hip4-data`; reports in [hip4/reports/](hip4/reports/), latest run in [hip4/reports/latest.md](hip4/reports/latest.md).

- **Days covered:** 2 (2026-12-28 to 2026-12-29); started 2026-12-28T23:05 UTC
- **Runs:** 40 (OK 40)
- **Quotes posted:** 45; **fills:** 2 (19 shares); **settlements:** 0
- **Fees paid:** $0.0000
- **PnL:** realized $+0.00 (after fees), unrealized $-1.84
- **Equity:** $28.16 vs $30.00 start ($-1.84, -6.13%)
- **Latest run (2026-12-29 05:13 UTC):** OK, market #91871 xyz:XYZ100 >= 27911 at 12-29 21:00 UTC (out), 0 quotes, inventory #91871 19 NO @ 54.3c

| Day | Runs | Quotes | Fills | Settlements | Fees | Realized | Equity at end |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [2026-12-29](hip4/reports/2026-12-29.md) | 32 | 29 | 2 | 0 | $0.0000 | $+0.00 | $28.16 |
| [2026-12-28](hip4/reports/2026-12-28.md) | 8 | 16 | 0 | 0 | $0.0000 | $+0.00 | $30.00 |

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
