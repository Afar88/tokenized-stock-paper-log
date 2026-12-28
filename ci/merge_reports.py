#!/usr/bin/env python3
"""Merge the source bot's report files into this repo without ever losing a row (stdlib only).

    python3 ci/merge_reports.py <source reports dir> <dest reports dir>

- reports/latest.md is copied as is (it only ever describes the last run).
- reports/YYYY-MM-DD.md (one table row per run) is merged: the result keeps every
  row already saved here plus any new row from the source, in time order. So if
  the source file is shorter, was reset, or disappears, nothing saved here is lost.
  When the source adds columns, saved rows are re-expressed in the new columns
  (missing cells read n/a) and a run already saved is replaced by its source copy.
"""
from __future__ import annotations

import re
import shutil
import sys
from pathlib import Path

DAY_RE = re.compile(r"^\d{4}-\d{2}-\d{2}\.md$")
SEP_RE = re.compile(r"^\|\s*:?-{3,}")


def cells(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def split(text: str) -> tuple[list[str], list[str]]:
    """Return (preamble incl. the LAST table header + separator, data rows of every table).

    Each data row is re-expressed in the last header's columns, so a day file whose
    columns changed mid-day (an older table above a newer one) keeps every row."""
    lines = text.splitlines()
    pre: list[str] = []
    header: list[str] | None = None
    head_lines: list[str] = []
    out_cols: list[str] | None = None
    raw: list[tuple[list[str], list[str]]] = []
    for i, ln in enumerate(lines):
        st = ln.strip()
        if SEP_RE.match(st) and i > 0 and lines[i - 1].strip().startswith("|"):
            header = cells(lines[i - 1])
            out_cols = header
            head_lines = [lines[i - 1], ln]
            if raw and raw[-1][1] == header:   # the header line itself was read as a row
                raw.pop()
            continue
        if st.startswith("|"):
            if header is None:
                raw.append(([], cells(st)))
            else:
                raw.append((header, cells(st)))
        elif header is None:
            pre.append(ln)
    if out_cols is None:
        return lines, []
    rows = []
    for cols, c in raw:
        if not cols:
            continue
        if cols == out_cols:
            rows.append("| " + " | ".join(c) + " |")
        else:
            m = {cols[j]: (c[j] if j < len(c) else "") for j in range(len(cols))}
            rows.append("| " + " | ".join(m.get(k, "gap" if k == "Mode" else "n/a") for k in out_cols) + " |")
    while pre and not pre[-1].strip():
        pre.pop()
    return pre + ([""] if pre else []) + head_lines, rows


def time_key(row: str) -> str:
    c = cells(row)
    return c[0] if c else ""


def row_key(row: str, cols: list[str]) -> tuple:
    """Identity of a run row: time + the fields every format has (so a converted old row matches its new copy)."""
    c = cells(row)
    m = {cols[j].lower(): (c[j] if j < len(c) else "") for j in range(len(cols))}
    return tuple(m.get(k, "") for k in ("time (utc)", "status", "routes quoted", "best route", "opened", "closed"))


def merge(src_text: str, dst_text: str | None) -> str:
    s_head, s_rows = split(src_text)
    if dst_text is None:
        head, rows = s_head, s_rows
    else:
        d_head, d_rows = split(dst_text)
        s_cols = cells(s_head[-2]) if len(s_head) >= 2 else []
        d_cols = cells(d_head[-2]) if len(d_head) >= 2 else []
        use_src = len(s_cols) >= len(d_cols)   # keep the wider (newer) set of columns
        head = s_head if use_src else d_head
        cols = s_cols if use_src else d_cols

        def conv(rows: list[str], frm: list[str]) -> list[str]:
            if not frm or frm == cols:
                return rows
            out = []
            for r in rows:
                c = cells(r)
                m = {frm[j]: (c[j] if j < len(c) else "") for j in range(len(frm))}
                out.append("| " + " | ".join(m.get(k, "gap" if k == "Mode" else "n/a") for k in cols) + " |")
            return out

        d_rows = conv(d_rows, d_cols)
        s_rows = conv(s_rows, s_cols)
        by_key = {}
        for r in d_rows:
            by_key.setdefault(row_key(r, cols), r)
        for r in s_rows:   # the source copy wins for the same run
            by_key[row_key(r, cols)] = r
        rows = list(by_key.values())
    rows = sorted(dict.fromkeys(rows), key=time_key)  # stable; drop exact duplicates
    return "\n".join(head + rows) + "\n"


def main() -> int:
    src, dst = Path(sys.argv[1]), Path(sys.argv[2])
    dst.mkdir(parents=True, exist_ok=True)
    if not src.is_dir():
        print(f"no source reports dir at {src}; nothing to merge")
        return 0
    for f in sorted(src.glob("*.md")):
        out = dst / f.name
        if DAY_RE.match(f.name):
            old = out.read_text(encoding="utf-8") if out.exists() else None
            new = merge(f.read_text(encoding="utf-8"), old)
            n_old = len(split(old)[1]) if old else 0
            n_src = len(split(f.read_text(encoding="utf-8"))[1])
            n_new = len(split(new)[1])
            if old != new:
                out.write_text(new, encoding="utf-8")
            print(f"{f.name}: kept {n_old}, source {n_src}, now {n_new}")
        else:
            shutil.copyfile(f, out)
            print(f"{f.name}: copied")
    return 0


if __name__ == "__main__":
    sys.exit(main())
