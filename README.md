# tokenized-stock-paper-log

Permanent log of the paper (pretend-money) bots in [tokenized-stock-scanner](https://github.com/Afar88/tokenized-stock-scanner). No live trades, no keys, no secrets. Not financial advice.

- **Active: HIP-4 paper market-maker.** The scanner repo's HIP-4 bot keeps only its latest state on the `hip4-data` branch (replaced every run). Once an hour this repo copies it into **[hip4/](hip4/)**: `hip4/reports/YYYY-MM-DD.md` (merged row by row, never loses a row), `hip4/reports/latest.md`, `hip4/db/hip4_paper.sqlite` (latest ledger) and `hip4/events.jsonl`, via [`ci/sync_hip4.sh`](ci/sync_hip4.sh). [SUMMARY.md](SUMMARY.md) opens with a "HIP-4 market maker (paper)" section: days, runs, quotes, fills, fees, PnL and equity vs $30.
- **Archived: tokenized-stock paper bot (retired 2026-12-28).** Its `paper-data` branch is no longer synced. Its reports in [reports/](reports/) and ledger snapshot in `db/paper_trades.db` stay here as history, and SUMMARY.md keeps its sections under "Archived".

## How the sync works

[`.github/workflows/sync-reports.yml`](.github/workflows/sync-reports.yml) runs once an hour (an outside cron-job.org timer calls it with `workflow_dispatch`; it also has a schedule as a backup) and on demand:

1. Fetches the `hip4-data` branch of the public source repo anonymously (no token needed).
2. Merges each day's report into `hip4/reports/` with [`ci/merge_reports.py`](ci/merge_reports.py): a day's file here only ever gains rows.
3. Copies the ledger to `hip4/db/hip4_paper.sqlite` and the event log to `hip4/events.jsonl`.
4. Regenerates `SUMMARY.md` with [`ci/summary.py`](ci/summary.py) (stdlib Python).
5. Commits to `main` only if something changed, and retries the push if it races another commit.

## Run it now / stop it

- **Run now:** Actions tab → **Sync reports** → **Run workflow** (branch `main`).
- **Stop:** Actions tab → **Sync reports** → `…` → **Disable workflow** (and pause the cron-job.org timer). Everything already saved here stays.
- **Rebuild the summary locally:** `python3 ci/summary.py .`
