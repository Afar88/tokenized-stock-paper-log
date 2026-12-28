# tokenized-stock-paper-log

Paper-trading reports from [tokenized-stock-scanner](https://github.com/Afar88/tokenized-stock-scanner) (pretend money, no live trades).

The scanner's paper bot runs every 15 minutes and keeps only its **latest** state on the `paper-data` branch (that branch is replaced on every run). This repo is the permanent log: once an hour it copies the bot's reports here, so the history survives even if the source branch is ever reset. Paper only: no keys, no secrets, no real money. Not financial advice.

## Where to look

- **[SUMMARY.md](SUMMARY.md)**: days covered, total runs, runs by status (OK / NO_DATA / ERROR), entries opened, open positions, cumulative paper PnL, the best net edge seen and on which route, and a per-day table.
- **[reports/](reports/)**: `reports/YYYY-MM-DD.md` has one row per bot run that day (UTC); `reports/latest.md` is the last run in full.
- **db/paper_trades.db**: the latest snapshot of the bot's SQLite ledger (overwritten each sync). Open it with `sqlite3`, or from the scanner repo run `python3 scanner.py --paper-report --db db/paper_trades.db`.

## HIP-4 market maker (paper)

The scanner repo also runs a paper market-maker for Hyperliquid HIP-4 outcome markets (branch `hip4-data`). Each sync copies it into **[hip4/](hip4/)**: `hip4/reports/YYYY-MM-DD.md` (merged row by row, like the stock reports), `hip4/reports/latest.md`, `hip4/db/hip4_paper.sqlite` (latest ledger) and `hip4/events.jsonl`, via [`ci/sync_hip4.sh`](ci/sync_hip4.sh). SUMMARY.md has a "HIP-4 market maker (paper)" section: days, runs, quotes, fills, fees, PnL and equity vs $30.

## How the sync works

[`.github/workflows/sync-reports.yml`](.github/workflows/sync-reports.yml) runs **every hour at :07** (`cron: 7 * * * *`) and on demand:

1. Fetches the `paper-data` branch of the public source repo anonymously (no token needed).
2. Merges each day's report into `reports/` with [`ci/merge_reports.py`](ci/merge_reports.py): a day's file here only ever gains rows. If the source file is shorter or was reset, the rows already saved here are kept and new ones are added in time order.
3. Copies `paper_trades.db` to `db/paper_trades.db`.
4. Regenerates `SUMMARY.md` with [`ci/summary.py`](ci/summary.py) (stdlib Python).
5. Commits to `main` only if something changed, and retries the push if it races another commit.

Runs never overlap and are capped at 10 minutes. GitHub starts scheduled runs on a best-effort basis, so a sync can be late or skipped now and then; the next one catches up, since the merge never drops rows.

## Run it now / stop it

- **Run now:** Actions tab → **Sync reports** → **Run workflow** (branch `main`), or `gh workflow run sync-reports.yml -R Afar88/tokenized-stock-paper-log`.
- **Stop:** Actions tab → **Sync reports** → `…` → **Disable workflow**, or `gh workflow disable sync-reports.yml -R Afar88/tokenized-stock-paper-log`. Enable it again the same way. Everything already saved here stays.
- **Rebuild the summary locally:** `python3 ci/summary.py .`

## Staying alive (60-day rule)

GitHub turns off scheduled workflows in a public repo after 60 days with no repository activity. While the paper bot is running, its reports change every 15 minutes, so this workflow commits to `main` every hour, and those commits count as activity and keep the schedule alive. If the source bot stops for 60+ days, no new commits are made and GitHub may disable this workflow too; re-enable it from the Actions tab when the bot is back.
