#!/usr/bin/env python3
"""Merge the source bot's report files into this repo without ever losing a row (stdlib only).

    python3 ci/merge_reports.py <source reports dir> <dest reports dir>

- reports/latest.md is copied as is (it only ever describes the last run).
- reports/YYYY-MM-DD.md (one table row per run) is merged: the result keeps every
  row already saved here plus any new row from the source, in time order. So if
  the source file is shorter, was reset, or disappears, nothing saved here is lost.
"""
from __future__ import annotations

import re
import shutil
import sys
from pathlib import Path

DAY_RE = re.compile(r"^\d{4}-\d{2}-\d{2}\.md$")
SEP_RE = re.compile(r"^\|\s*:?-{3,}")


def split(text: str) -> tuple[list[str], list[str]]:
    """Return (preamble incl. table header + separator, data rows)."""
    lines = text.splitlines()
    for i, ln in enumerate(lines):
        if SEP_RE.match(ln.strip()):
            head = lines[: i + 1]
            rows = [l for l in lines[i + 1:] if l.strip().startswith("|")]
            return head, rows
    return lines, []  # no table yet


def time_key(row: str) -> str:
    cells = [c.strip() for c in row.strip().strip("|").split("|")]
    return cells[0] if cells else ""


def merge(src_text: str, dst_text: str | None) -> str:
    s_head, s_rows = split(src_text)
    if dst_text is None:
        head, rows = s_head, s_rows
    else:
        d_head, d_rows = split(dst_text)
        head = s_head if s_rows or len(s_head) >= len(d_head) else d_head
        seen = set(d_rows)
        rows = list(d_rows) + [r for r in s_rows if r not in seen and not seen.add(r)]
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
