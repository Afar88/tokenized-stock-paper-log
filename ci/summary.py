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
        tables = {r[0] for r in con.execute("SELECT name FROM sqlite_master WHERE type='table'")}
        if "maker_positions" in tables:
            meta = dict(con.execute("SELECT key, value FROM meta").fetchall()) if "meta" in tables else {}
            rows = [dict(zip([c[0] for c in cur.description], r)) for cur in [con.execute("SELECT * FROM maker_positions")]
                    for r in cur.fetchall()]
            closed = [r for r in rows if r["status"] == "CLOSED"]
            parts = {"perp": 0.0, "token": 0.0, "fees": 0.0, "gas": 0.0, "funding": 0.0, "net": 0.0}
            for r in closed:
                q = float(r["short_qty"])
                perp = q * (float(r["short_px"]) - float(r["cover_px"] or 0)) if r["cover_px"] else 0.0
                tok = float(r["sell_usd"] or 0) - float(r["hedge_cost_usd"] or 0) if r["sell_usd"] is not None else 0.0
                fees = float(r["short_fee_usd"] or 0) + float(r["cover_fee_usd"] or 0)
                gas = float(r["hedge_gas_usd"] or 0) + float(r["sell_gas_usd"] or 0)
                fund = float(r["funding_usd"] or 0)
                for k, v in (("perp", perp), ("token", tok), ("fees", fees), ("gas", gas), ("funding", fund)):
                    parts[k] += v
                parts["net"] += perp + tok - fees - gas + fund
            orders = {(a, b): n for a, b, n in con.execute(
                "SELECT side, status, COUNT(*) FROM maker_orders GROUP BY side, status")} if "maker_orders" in tables else {}
            adv = [(float(r["fair_at_hedge"]) / float(r["short_px"]) - 1) * 100 for r in rows
                   if r["fair_at_hedge"] and r["entry_kind"] == "maker"]
            out["maker"] = {"positions": len(rows), "closed": len(closed),
                            "open": sum(1 for r in rows if r["status"] != "CLOSED"),
                            "takers": sum(1 for r in rows if r["entry_kind"] == "taker"),
                            "asks": sum(n for (a, _), n in orders.items() if a == "ASK_OPEN"),
                            "asks_filled": orders.get(("ASK_OPEN", "FILLED"), 0),
                            "bids": sum(n for (a, _), n in orders.items() if a == "BID_CLOSE"),
                            "bids_filled": orders.get(("BID_CLOSE", "FILLED"), 0),
                            "adverse": (sum(adv) / len(adv)) if adv else None, **parts,
                            "capital": float(meta.get("maker_capital_usd") or 0), "started": meta.get("maker_started_at")}
        con.close()
        return out
    except sqlite3.Error as exc:
        return {"error": str(exc)}


GRADE_TYPES = {"crypto_daily": "crypto daily", "crypto_binary": "crypto binary", "stock_index": "stock/index binary"}


def hip4_grading(con, state: dict) -> list[str]:
    """'Self-grading' lines from the HIP-4 ledger's grading tables (schema v3+); a note when they are not there yet."""
    import json as _json
    tables = {r[0] for r in con.execute("SELECT name FROM sqlite_master WHERE type='table'")}
    L = ["", "### Self-grading", ""]
    if not {"fill_grades", "markouts", "calibration"} <= tables:
        return L + ["Not in this ledger snapshot yet (grading tables arrive with schema v3)."]
    c = lambda x: "n/a" if x is None else f"{x*100:+.2f}c"
    nf = con.execute("SELECT COUNT(*), COALESCE(SUM(qty),0) FROM fill_grades").fetchone()
    st = dict(con.execute("SELECT status, COUNT(*) FROM markouts WHERE horizon!='settle' GROUP BY status").fetchall())
    g = con.execute("SELECT COUNT(DISTINCT fill_id) FROM markouts WHERE horizon!='settle' AND status='ok'").fetchone()[0]
    L.append(f"- **Fills graded:** {g} of {nf[0]} ({int(nf[1])} shares); timed markouts ok {st.get('ok', 0)}, "
             f"pending {st.get('pending', 0)}, missing {st.get('missing', 0)}. Markout = PnL per share vs our fill price, "
             "from our side, against the later book mid (share-weighted).")
    rows = con.execute("SELECT g.market_type, g.side, m.horizon, SUM(m.markout*g.qty)/SUM(g.qty), COUNT(*) FROM markouts m "
                       "JOIN fill_grades g ON g.fill_id=m.fill_id WHERE m.status='ok' GROUP BY 1, 2, 3").fetchall()
    if rows:
        agg: dict = {}
        for mt, side, h, a, n in rows:
            agg.setdefault((mt, side), {})[h] = (a, n)
        for h, a, n in con.execute("SELECT m.horizon, SUM(m.markout*g.qty)/SUM(g.qty), COUNT(*) FROM markouts m JOIN fill_grades g "
                                   "ON g.fill_id=m.fill_id WHERE m.status='ok' GROUP BY 1"):
            agg.setdefault(("all", "all"), {})[h] = (a, n)
        hs = ["10m", "30m", "60m", "settle"]
        L += ["", "| Market type | Side | +10m | +30m | +60m | At settlement |", "| :--- | :--- | ---: | ---: | ---: | ---: |"]
        for (mt, side), d in sorted(agg.items(), key=lambda kv: (kv[0][0] == "all", kv[0])):
            L.append(f"| {'**all**' if mt == 'all' else GRADE_TYPES.get(mt, mt)} | {'' if side == 'all' else side} | "
                     + " | ".join(f"{c(d[h][0])} (n={d[h][1]})" if h in d else "n/a" for h in hs) + " |")
    cal = con.execute("SELECT market_type, COUNT(*), AVG(brier_model), AVG(brier_book), AVG(ll_model), AVG(ll_book) "
                      "FROM calibration GROUP BY 1").fetchall()
    f4 = lambda x: "n/a" if x is None else f"{x:.4f}"
    if cal:
        tot = con.execute("SELECT COUNT(*), AVG(brier_model), AVG(brier_book), AVG(ll_model), AVG(ll_book) FROM calibration").fetchone()
        L += ["", f"- **Calibration:** {tot[0]} settled markets scored; model Brier {f4(tot[1])} vs book Brier {f4(tot[2])} "
                  f"(log loss {f4(tot[3])} vs {f4(tot[4])}); lower is better.", "",
              "| Market type | Settled | Model Brier | Book Brier | Model log loss | Book log loss |",
              "| :--- | ---: | ---: | ---: | ---: | ---: |"]
        L += [f"| {GRADE_TYPES.get(mt, mt)} | {n} | {f4(a)} | {f4(b)} | {f4(x)} | {f4(y)} |" for mt, n, a, b, x, y in cal]
    else:
        L += ["", "- **Calibration:** no settled market scored yet."]
    try:
        lrn = _json.loads(state.get("learning", "{}")) or {}
    except ValueError:
        lrn = {}
    wm, vw = lrn.get("width_mult") or {}, lrn.get("vol_w") or {}
    L.append("")
    L.append("- **Auto-tuning (gated):** " + "; ".join(
        f"{GRADE_TYPES[t]} width x{wm.get(t, 1.0):.2f}, realized-vol weight {vw.get(t, 0.5):.2f}" for t in GRADE_TYPES))
    if "tuning_changes" in tables:
        ch = con.execute("SELECT day, market_type, param, old, new, reason FROM tuning_changes ORDER BY id DESC LIMIT 5").fetchall()
        L += [f"  - {d} {GRADE_TYPES.get(mt, mt)} {p} {o:g} -> {n:g}: {why}" for d, mt, p, o, n, why in ch] or ["  - no tuning changes yet"]
    return L


def hip4_section(root: Path) -> list[str]:
    """'HIP-4 market maker (paper)' section from hip4/db/hip4_paper.sqlite (synced from the scanner's hip4-data branch)."""
    db = root / "hip4" / "db" / "hip4_paper.sqlite"
    L = ["## HIP-4 market maker (paper)", ""]
    if not db.exists():
        return L + ["No HIP-4 data synced yet (source: branch `hip4-data` of tokenized-stock-scanner).", ""]
    try:
        con = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
        q = lambda s, a=(): con.execute(s, a).fetchone()
        state = {k: v for k, v in con.execute("SELECT key, value FROM state")}
        import json as _json
        cap = float(_json.loads(state.get("capital_usd", "30")))
        started = _json.loads(state.get("started_at", "null"))
        runs = con.execute("SELECT ts, status, equity, realized, unrealized, position, market_name, market, quotes_posted, fills "
                           "FROM runs WHERE status!='RUNNING' ORDER BY ts").fetchall()
        n_q = q("SELECT COUNT(*) FROM orders")[0]
        f = q("SELECT COUNT(*), COALESCE(SUM(qty),0), COALESCE(SUM(fee),0), COALESCE(SUM(realized),0) FROM fills")
        st = q("SELECT COUNT(*), COALESCE(SUM(fee),0), COALESCE(SUM(realized),0) FROM settlements")
        per_day: dict[str, dict] = {}
        from datetime import datetime, timezone
        for ts, status, eq, *_ in runs:
            d = datetime.fromtimestamp(ts, timezone.utc).strftime("%Y-%m-%d")
            x = per_day.setdefault(d, {"runs": 0, "status": {}, "eq": None})
            x["runs"] += 1; x["status"][status] = x["status"].get(status, 0) + 1; x["eq"] = eq
        day_q = {}
        for d, n in con.execute("SELECT strftime('%Y-%m-%d', r.ts, 'unixepoch'), COUNT(*) FROM orders o JOIN runs r ON r.run_id=o.run_id GROUP BY 1"):
            day_q[d] = n
        day_f = {d: (n, fee, real) for d, n, fee, real in con.execute(
            "SELECT strftime('%Y-%m-%d', ts, 'unixepoch'), COUNT(*), SUM(fee), SUM(realized) FROM fills GROUP BY 1")}
        day_s = {d: (n, fee, real) for d, n, fee, real in con.execute(
            "SELECT strftime('%Y-%m-%d', ts, 'unixepoch'), COUNT(*), SUM(fee), SUM(realized) FROM settlements GROUP BY 1")}
        try:
            grading = hip4_grading(con, state)
        except sqlite3.Error as exc:
            grading = ["", "### Self-grading", "", f"Grading tables could not be read: {exc}"]
        con.close()
    except (sqlite3.Error, ValueError) as exc:
        return L + [f"HIP-4 ledger could not be read: {exc}", ""]
    if not runs:
        return L + ["The HIP-4 ledger has no runs yet.", ""]
    last = runs[-1]
    eq, real, unreal = last[2], last[3], last[4]
    by_status: dict[str, int] = {}
    for r in runs:
        by_status[r[1]] = by_status.get(r[1], 0) + 1
    days = sorted(per_day)
    L += ["Pretend $" + f"{cap:,.0f}" + " quoting Hyperliquid HIP-4 outcome markets (public data, no keys, no orders). "
          "Source: branch `hip4-data`; reports in [hip4/reports/](hip4/reports/), latest run in "
          "[hip4/reports/latest.md](hip4/reports/latest.md).", "",
          f"- **Days covered:** {len(days)} ({days[0]} to {days[-1]}); started {str(started)[:16]} UTC",
          f"- **Runs:** {len(runs)} (" + ", ".join(f"{k} {v}" for k, v in sorted(by_status.items())) + ")",
          f"- **Quotes posted:** {n_q}; **fills:** {f[0]} ({int(f[1])} shares); **settlements:** {st[0]}",
          f"- **Fees paid:** ${f[2] + st[1]:,.4f}",
          f"- **PnL:** realized {usd(real)} (after fees), unrealized {usd(unreal)}",
          f"- **Equity:** ${eq:,.2f} vs ${cap:,.2f} start ({usd(eq - cap)}, {(eq - cap) / cap * 100:+.2f}%)",
          f"- **Latest run ({datetime.fromtimestamp(last[0], timezone.utc):%Y-%m-%d %H:%M} UTC):** {last[1]}, market "
          f"{('#' + str(last[7]) + ' ' + (last[6] or '')) if last[7] else 'none'}, {last[8] or 0} quotes, inventory {last[5] or 'flat'}",
          "", "| Day | Runs | Quotes | Fills | Settlements | Fees | Realized | Equity at end |",
          "| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"]
    for d in reversed(days):
        fn_, ff, fr = day_f.get(d, (0, 0, 0)); sn, sf, sr = day_s.get(d, (0, 0, 0))
        L.append(f"| [{d}](hip4/reports/{d}.md) | {per_day[d]['runs']} | {day_q.get(d, 0)} | {fn_} | {sn} | "
                 f"${(ff or 0) + (sf or 0):,.4f} | {usd((fr or 0) + (sr or 0))} | ${per_day[d]['eq']:,.2f} |")
    return L + grading + [""]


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
         "Pretend money only: logs from the [tokenized-stock-scanner](https://github.com/Afar88/tokenized-stock-scanner) repo's "
         "HIP-4 paper market-maker. Regenerated on every sync by `ci/summary.py`. All times UTC. Not financial advice.", ""]
    L += hip4_section(ROOT)
    archive_at = len(L)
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
                     "is +0.15% (the bot ran in funding-carry mode from 2026-12-28 and in maker mode since 2026-12-29)")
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
        mk = (db or {}).get("maker")
        if mk:
            from datetime import datetime, timezone
            apr = None
            if mk["started"] and mk["capital"] > 0:
                t0 = datetime.fromisoformat(mk["started"])
                t0 = t0 if t0.tzinfo else t0.replace(tzinfo=timezone.utc)
                mdays = (datetime.now(timezone.utc) - t0).total_seconds() / 86400
                apr = mk["net"] / mk["capital"] / mdays * 365 * 100 if mdays >= 1 / 24 else None
            avg = f"{usd(mk['net'] / mk['closed'])} per round trip" if mk["closed"] else "no round trips yet"
            L += ["", "## Maker book (from the ledger snapshot)", "",
                  f"- **Realized net:** {usd(mk['net'])} = short PnL {usd(mk['perp'])} + token PnL {usd(mk['token'])} "
                  f"- fees {usd(mk['fees'])} - gas {usd(mk['gas'])} + funding {usd(mk['funding'])} ({avg})",
                  f"- **Realized APR on capital:** {('n/a' if apr is None else f'{apr:+.2f}%')} on ${mk['capital']:,.0f} "
                  f"since {str(mk['started'])[:16]} UTC (open inventory is in `reports/latest.md`)",
                  f"- **Quotes:** asks filled {mk['asks_filled']}/{mk['asks']}, closing bids filled {mk['bids_filled']}/{mk['bids']}; "
                  f"{mk['closed']} round trips, {mk['open']} open, {mk['takers']} taker entries; average adverse selection "
                  f"{pct(mk['adverse'])} (fair at hedge vs our ask)",
                  "- Paper fills are conservative (HL 1m candles must trade through a quote by a tick before the next run; "
                  "hedge at the next run's executable quote). A real maker bot re-quotes within seconds."]
        L += ["", "## Per day", "",
              "| Day | Mode | Runs | OK | NO_DATA | ERROR | Opened | Closed | Best net | Best route | Open at end | PnL at end | Strategy net | Strategy APR |",
              "| :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- | ---: | ---: | ---: | ---: |"]
        for d in reversed(per_day):
            L.append(f"| [{d['day']}](reports/{d['day']}.md) | {d['mode'] or 'gap'} | {d['runs']} | {d['OK']} | {d['NO_DATA']} | {d['ERROR']} | "
                     f"{d['opened']} | {d['closed']} | {pct(d['best'])} | {d['best_route'] or 'n/a'} | {d['open']} | {usd(d['pnl'])} | "
                     f"{usd(d['net'])} | {d['apr'] or 'n/a'} |")
    L += ["", "Last stock-bot run in full: [reports/latest.md](reports/latest.md)."]
    # everything after the HIP-4 section is the retired stock bot: keep it as archived history
    stock = [("#" + ln) if ln.startswith("## ") else ln for ln in L[archive_at:]]
    L = L[:archive_at] + ["## Archived: tokenized-stock paper bot (retired 2026-12-28)", "",
                          "No longer synced. The stock bot was retired on 2026-12-28; its code is in the scanner repo's git "
                          "history and its last state on its `paper-data` branch. The figures below are frozen from "
                          "`reports/` and `db/paper_trades.db` in this repo.", ""] + stock
    (ROOT / "SUMMARY.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"SUMMARY.md: {len(days)} days, {total} runs")
    return 0


if __name__ == "__main__":
    sys.exit(main())
