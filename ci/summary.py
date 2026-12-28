#!/usr/bin/env python3
"""Regenerate SUMMARY.md from reports/YYYY-MM-DD.md (and db/paper_trades.db when present). Stdlib only.

    python3 ci/summary.py [repo root]
"""
from __future__ import annotations

import re
import sqlite3
import sys
from pathlib import Path

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
DAY_RE = re.compile(r"^(\d{4}-\d{2}-\d{2})\.md$")
SEP_RE = re.compile(r"^\|\s*:?-{3,}")
NUM_RE = re.compile(r"[-+]?\d[\d,]*\.?\d*")


def cells(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def num(s: str | None) -> float | None:
    if not s:
        return None
    m = NUM_RE.search(s.replace("$", ""))
    if not m:
        return None
    try:
        return float(m.group(0).replace(",", ""))
    except ValueError:
        return None


def read_day(path: Path) -> list[dict]:
    lines = path.read_text(encoding="utf-8").splitlines()
    header, rows = None, []
    for i, ln in enumerate(lines):
        if SEP_RE.match(ln.strip()) and i > 0:
            header = [h.lower() for h in cells(lines[i - 1])]
            continue
        if header and ln.strip().startswith("|"):
            c = cells(ln)
            rows.append({header[j]: (c[j] if j < len(c) else "") for j in range(len(header))})
    return rows


def col(row: dict, *names: str) -> str:
    for n in names:
        for k, v in row.items():
            if k.startswith(n):
                return v
    return ""


def usd(x: float | None) -> str:
    return "n/a" if x is None else f"${x:+,.2f}"


def pct(x: float | None) -> str:
    return "n/a" if x is None else f"{x:+.3f}%"


def db_stats(db: Path) -> dict | None:
    if not db.exists():
        return None
    try:
        con = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
        q = lambda s: con.execute(s).fetchone()
        out = {
            "opened_total": q("SELECT COUNT(*) FROM positions")[0],
            "open_now": q("SELECT COUNT(*) FROM positions WHERE status='OPEN'")[0],
            "closed": q("SELECT COUNT(*) FROM positions WHERE status!='OPEN'")[0],
            "realized": q("SELECT COALESCE(SUM(realized_pnl_usd),0) FROM positions WHERE status!='OPEN'")[0],
            "unrealized": q("SELECT COALESCE(SUM(unrealized_pnl_usd),0) FROM positions WHERE status='OPEN'")[0],
            "wins": q("SELECT COUNT(*) FROM positions WHERE status!='OPEN' AND realized_pnl_usd>0")[0],
        }
        cols = {r[1] for r in con.execute("PRAGMA table_info(positions)")}
        if "strategy" in cols:
            meta = dict(con.execute("SELECT key, value FROM meta").fetchall())
            c = q("""SELECT COUNT(*), COALESCE(SUM(funding_accrued_usd),0), COALESCE(SUM(fees_usd),0),
                     COALESCE(SUM(spot_pnl_usd),0), COALESCE(SUM(perp_pnl_usd),0),
                     COALESCE(SUM(CASE WHEN status='OPEN' THEN unrealized_pnl_usd + realized_partial_usd
                                       ELSE realized_pnl_usd END),0),
                     COALESCE(SUM(CASE WHEN status='OPEN' THEN 1 ELSE 0 END),0),
                     COALESCE(SUM(CASE WHEN status='OPEN' THEN margin_usd ELSE 0 END),0),
                     COALESCE(SUM(CASE WHEN status='OPEN' THEN size_usd ELSE 0 END),0),
                     COALESCE(SUM(CASE WHEN exit_reason LIKE 'ROTATE%' THEN 1 ELSE 0 END),0)
                     FROM positions WHERE strategy='carry'""")
            out["carry"] = {"positions": c[0], "funding": c[1], "fees": c[2], "spot": c[3], "perp": c[4], "net": c[5],
                            "open": c[6], "open_margin": c[7], "open_notional": c[8], "rotations": c[9],
                            "budget": float(meta.get("carry_budget_usd") or 0), "reserve0": float(meta.get("initial_reserve_usd") or 0),
                            "started": meta.get("carry_started_at")}
        con.close()
        return out
    except sqlite3.Error as exc:
        return {"error": str(exc)}


def main() -> int:
    rdir = ROOT / "reports"
    days = []
    for f in sorted(rdir.glob("*.md")) if rdir.is_dir() else []:
        m = DAY_RE.match(f.name)
        if m:
            days.append((m.group(1), read_day(f)))

    total = 0
    by_status: dict[str, int] = {}
    opened = closed = 0
    best = (None, "", "")  # (net, route, when)
    last = None
    per_day = []
    for day, rows in days:
        d = {"day": day, "runs": len(rows), "OK": 0, "NO_DATA": 0, "ERROR": 0, "opened": 0, "closed": 0,
             "best": None, "best_route": "", "open": "n/a", "pnl": None, "mode": "", "net": None, "apr": ""}
        for r in rows:
            total += 1
            st = col(r, "status").upper() or "?"
            by_status[st] = by_status.get(st, 0) + 1
            if st in d:
                d[st] += 1
            o, c = num(col(r, "opened")), num(col(r, "closed"))
            d["opened"] += int(o or 0); d["closed"] += int(c or 0)
            net = num(col(r, "best executable net", "best net"))
            route = col(r, "best route", "route")
            if net is not None:
                if d["best"] is None or net > d["best"]:
                    d["best"], d["best_route"] = net, route
                if best[0] is None or net > best[0]:
                    best = (net, route, f"{day} {col(r, 'time')} UTC")
            u, rl = num(col(r, "unrealized")), num(col(r, "realized"))
            if u is not None or rl is not None:
                d["pnl"] = (u or 0) + (rl or 0)
                d["open"] = col(r, "open positions") or "n/a"
                last = {"when": f"{day} {col(r, 'time')} UTC", "u": u, "r": rl, "open": d["open"]}
            if col(r, "mode"):
                d["mode"] = col(r, "mode")
            if num(col(r, "net pnl")) is not None:
                d["net"] = num(col(r, "net pnl"))
                d["apr"] = col(r, "apr on capital")
        opened += d["opened"]; closed += d["closed"]
        per_day.append(d)

    db = db_stats(ROOT / "db" / "paper_trades.db")

    L = ["# Paper trading summary", "",
         "Pretend money only: logs from the [tokenized-stock-scanner](https://github.com/Afar88/tokenized-stock-scanner) paper bot. "
         "Regenerated on every sync by `ci/summary.py`. All times UTC. Not financial advice.", ""]
    if not days:
        L.append("No report files yet.")
    else:
        L += ["## Totals", "",
              f"- **Days covered:** {len(days)} ({days[0][0]} to {days[-1][0]})",
              f"- **Total runs logged:** {total}",
              "- **Runs by status:** " + ", ".join(f"{k} {by_status.get(k, 0)}" for k in ("OK", "NO_DATA", "ERROR"))
              + "".join(f", {k} {v}" for k, v in sorted(by_status.items()) if k not in ("OK", "NO_DATA", "ERROR")),
              f"- **Paper entries opened:** {opened}; positions closed: {closed}"]
        if last:
            cum = (last["u"] or 0) + (last["r"] or 0)
            L.append(f"- **Open positions (latest run, {last['when']}):** {last['open']}")
            L.append(f"- **Cumulative paper PnL:** {usd(cum)} (realized {usd(last['r'])}, unrealized {usd(last['u'])})")
        if best[0] is not None:
            L.append(f"- **Best executable net edge seen:** {pct(best[0])} on {best[1]} ({best[2]}); the gap mode's entry threshold "
                     "is +0.15% (the bot runs in funding-carry mode since 2026-12-28)")
        if db and "error" not in db:
            wr = f"{100*db['wins']/db['closed']:.1f}%" if db["closed"] else "n/a"
            L.append(f"- **Ledger snapshot (`db/paper_trades.db`):** {db['opened_total']} positions ever opened, "
                     f"{db['open_now']} open, {db['closed']} closed, realized {usd(db['realized'])}, "
                     f"unrealized {usd(db['unrealized'])}, win rate {wr}")
        elif db:
            L.append(f"- Ledger snapshot could not be read: {db['error']}")
        car = (db or {}).get("carry")
        if car and car["positions"]:
            from datetime import datetime, timezone
            cap = car["budget"] + car["reserve0"] + car["open_margin"]
            apr = None
            if car["started"] and cap > 0:
                t0 = datetime.fromisoformat(car["started"])
                t0 = t0 if t0.tzinfo else t0.replace(tzinfo=timezone.utc)
                cdays = (datetime.now(timezone.utc) - t0).total_seconds() / 86400
                apr = car["net"] / cap / cdays * 365 * 100 if cdays >= 1 / 24 else None
            L += ["", "## Funding-carry book (from the ledger snapshot)", "",
                  f"- **Net:** {usd(car['net'])} = funding {usd(car['funding'])} - fees {usd(car['fees'])} "
                  f"+ spot PnL {usd(car['spot'])} + short PnL {usd(car['perp'])} (+ trims/re-hedges "
                  f"{usd(car['net'] - car['funding'] + car['fees'] - car['spot'] - car['perp'])})",
                  f"- **APR on total capital:** {('n/a' if apr is None else f'{apr:+.2f}%')} on ${cap:,.2f} "
                  f"(spot budget ${car['budget']:,.0f} + initial reserve ${car['reserve0']:,.0f} + margin on open shorts "
                  f"${car['open_margin']:,.0f}) since {str(car['started'])[:16]} UTC",
                  f"- **Positions:** {car['positions']} carry pairs ever opened, {car['open']} open "
                  f"(${car['open_notional']:,.0f} notional), {car['rotations']} rotations",
                  "- Fees = HL taker fees + gas; DEX swap fees and price impact are inside the executable spot prices."]
        L += ["", "## Per day", "",
              "| Day | Mode | Runs | OK | NO_DATA | ERROR | Opened | Closed | Best net | Best route | Open at end | PnL at end | Carry net | Carry APR |",
              "| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- | ---: | ---: | ---: | ---: |"]
        for d in reversed(per_day):
            L.append(f"| [{d['day']}](reports/{d['day']}.md) | {d['mode'] or 'gap'} | {d['runs']} | {d['OK']} | {d['NO_DATA']} | {d['ERROR']} | "
                     f"{d['opened']} | {d['closed']} | {pct(d['best'])} | {d['best_route'] or 'n/a'} | {d['open']} | {usd(d['pnl'])} | "
                     f"{usd(d['net'])} | {d['apr'] or 'n/a'} |")
    L += ["", "Latest run in full: [reports/latest.md](reports/latest.md)."]
    (ROOT / "SUMMARY.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"SUMMARY.md: {len(days)} days, {total} runs")
    return 0


if __name__ == "__main__":
    sys.exit(main())
