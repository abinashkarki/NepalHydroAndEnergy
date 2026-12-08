#!/usr/bin/env python3
"""Sync the voice-pass tracker with current voice-hygiene findings.

The tracker (docs/operations/voice-pass-tracker.csv) has one row per finding.
Sync rules:
  * new findings are appended as ``todo`` with a phase and batch;
  * findings that no longer appear are marked ``done`` (unless ``skip``);
  * status/session/model/claim_diff/data_rows_added/notes are never overwritten.

Usage:
  scripts/voice_tracker.py --sync      # update the CSV
  scripts/voice_tracker.py             # print a summary only
"""
from __future__ import annotations

import argparse
import csv
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import validate_repo  # noqa: E402

TRACKER = ROOT / "docs" / "operations" / "voice-pass-tracker.csv"
FIELDS = [
    "key", "path", "category", "rule", "detail", "phase", "batch", "status",
    "session", "model", "claim_diff", "data_rows_added", "notes",
]
BATCH_SIZE = 8

# Pass 1 (P3) scope from docs/operations/two-plane-voice-plan-2026-12.md.
P3_FRONT_DOOR = {
    "syntheses/state-of-the-system", "syntheses/bottleneck-hierarchy", "syntheses/twenty-year-strategy",
    "syntheses/downstream-river-geopolitics", "syntheses/solar-role-in-winter-deficit",
    "syntheses/storage-shortlist-compared", "syntheses/bhotekoshi-trishuli-flood-2026",
    "syntheses/film-nepal-has-hydropower", "syntheses/unresolved-questions",
    "concepts/consumption-trajectory-outlook", "concepts/hybrid-siting-logic",
    "concepts/ipo-hydropower-bailout", "concepts/solar-hydro-complementarity",
}
P3_WATCHLIST = {f"entities/{s}" for s in (
    "betan-karnali", "nalsyau-gad", "phukot-karnali", "upper-trishuli-1", "uttarganga-storage")}
P3_RIVERS = {f"concepts/{s}" for s in (
    "bay-of-bengal-terminal", "gandak-ganges-merge", "ganges-padma-transition", "ghaghara-ganges-merge",
    "kosi-ganges-merge", "mahakali-sharda-handoff", "padma-meghna-delta")}

GRID_TAGS = {"transmission", "substation", "distribution", "interconnection"}


def _grid_pages() -> set[str]:
    out = set()
    for page in (validate_repo.WIKI_PAGES / "entities").glob("*.md"):
        tags = set(validate_repo.extract_frontmatter_list(page.read_text(encoding="utf-8"), "tags"))
        if tags & GRID_TAGS:
            out.add(f"entities/{page.stem}")
    return out


GRID_PAGES = _grid_pages()
LINE_PREFIX_RE = re.compile(r"^L\d+:\s*")


def current_findings() -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    for category in validate_repo.PAGE_CATEGORIES:
        cat_dir = validate_repo.WIKI_PAGES / category
        if not cat_dir.is_dir():
            continue
        for page in sorted(cat_dir.glob("*.md")):
            text = page.read_text(encoding="utf-8")
            seen: Counter[tuple[str, str]] = Counter()
            for rule, detail in validate_repo.voice_hygiene_issues(page, text, category):
                stable = LINE_PREFIX_RE.sub("", detail)
                seen[(rule, stable)] += 1
                rel = page.relative_to(ROOT).as_posix()
                key = f"{rel}|{rule}|{stable}|{seen[(rule, stable)]}"
                rows.append({"key": key, "path": rel, "category": category, "rule": rule, "detail": detail})
    return rows


def phase_and_group(path: str, rules: set[str]) -> tuple[str, str]:
    ref = path.removeprefix("wiki/pages/").removesuffix(".md")
    if ref in P3_RIVERS:
        return "P3", "rivers"
    if ref in P3_WATCHLIST:
        return "P3", "watchlist"
    if ref in P3_FRONT_DOOR:
        return "P3", "front-door"
    if "legacy-meta-heading" in rules or ref in GRID_PAGES:
        return "P4", "grid"
    return "P4", ref.split("/")[0]


def load() -> list[dict[str, str]]:
    if not TRACKER.exists():
        return []
    with TRACKER.open(newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def sync(existing: list[dict[str, str]], found: list[dict[str, str]]) -> list[dict[str, str]]:
    by_key = {r["key"]: r for r in existing}
    found_keys = {f["key"] for f in found}
    for row in existing:
        if row["key"] not in found_keys and row["status"] not in ("done", "skip"):
            row["status"] = "done"
    # Pages already batched keep their batch; new pages get new batches.
    page_batch = {r["path"]: r["batch"] for r in existing if r.get("batch")}
    batch_counts: Counter[str] = Counter(b for b in page_batch.values())
    page_rules: dict[str, set[str]] = defaultdict(set)
    for f in found:
        page_rules[f["path"]].add(f["rule"])
    for f in found:
        if f["key"] in by_key:
            by_key[f["key"]]["detail"] = f["detail"]
            if by_key[f["key"]]["status"] == "done":
                by_key[f["key"]]["status"] = "todo"  # regression
            continue
        phase, group = phase_and_group(f["path"], page_rules[f["path"]])
        if f["path"] not in page_batch:
            prefix = f"{phase}-{group}"
            n = 1
            while batch_counts[f"{prefix}-{n:02d}"] >= BATCH_SIZE:
                n += 1
            page_batch[f["path"]] = f"{prefix}-{n:02d}"
            batch_counts[page_batch[f["path"]]] += 1
        row = {k: "" for k in FIELDS}
        row.update(f, phase=phase, batch=page_batch[f["path"]], status="todo")
        by_key[f["key"]] = row
        existing.append(row)
    return sorted(existing, key=lambda r: (r["phase"], r["batch"], r["path"], r["rule"], r["key"]))


def write(rows: list[dict[str, str]]) -> None:
    TRACKER.parent.mkdir(parents=True, exist_ok=True)
    with TRACKER.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDS, lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in FIELDS})


def summary(rows: list[dict[str, str]]) -> str:
    by = Counter((r["phase"], r["status"]) for r in rows)
    pages = defaultdict(set)
    for r in rows:
        if r["status"] != "done":
            pages[r["phase"]].add(r["path"])
    lines = [f"{phase} {status}: {n}" for (phase, status), n in sorted(by.items())]
    lines += [f"{phase} open pages: {len(p)}" for phase, p in sorted(pages.items())]
    return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--sync", action="store_true", help="write the tracker CSV")
    args = ap.parse_args()
    rows = sync(load(), current_findings())
    if args.sync:
        write(rows)
        print(f"Wrote {TRACKER.relative_to(ROOT)} ({len(rows)} rows)")
    print(summary(rows))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
