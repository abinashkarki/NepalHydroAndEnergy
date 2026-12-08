#!/usr/bin/env python3
"""Claim-diff: flag unsourced numbers/dates/links added and hedges removed in wiki page rewrites."""
import argparse
import csv
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

HEDGES = [
    "not published", "does not publish", "do not publish", "no public", "not documented",
    "unverified", "not verified", "secondary", "approximately", "about ", "estimated",
    "derived", "unclear", "not confirmed", "no record", "not disclosed", "reportedly",
]

UNITS = (r"(?:gwh|mwh|kwh|twh|mw|kw|gw|kv|mva|km2|km²|km|m3/s|m³/s|m|ha|%|percent|"
         r"billion|million|crore|lakh|thousand|npr|usd|nrs|rs)")
MONTHS = (r"(?:january|february|march|april|may|june|july|august|september|october|"
          r"november|december)")
NUM = r"\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?"
DATE_RES = [
    re.compile(r"\b\d{4}-\d{2}-\d{2}(?:\s*bs)?\b", re.I),
    re.compile(rf"\b\d{{1,2}}\s+{MONTHS}\s+\d{{4}}\b", re.I),
    re.compile(rf"\b{MONTHS}\s+\d{{1,2}},?\s+\d{{4}}\b", re.I),
    re.compile(r"\b(?:19|20)\d{2}\b"),
]
NUM_RE = re.compile(
    rf"(?<![\w.-])((?:(?:npr|usd|nrs|rs\.?)\s*)?(?:{NUM})(?:\s*(?:{UNITS}\b|%))*)", re.I)
LINK_RE = re.compile(r"\[\[([^\]|#]+)(?:[|#][^\]]*)?\]\]")
FRONT_RE = re.compile(r"\A---\n.*?\n---\n", re.S)
GEN_RE = re.compile(r"<!--\s*generated:([\w-]+):start\s*-->.*?<!--\s*generated:\1:end\s*-->", re.S)


def strip_text(text):
    """Drop YAML frontmatter and generated blocks."""
    return GEN_RE.sub("", FRONT_RE.sub("", text, count=1))


def normalise(tok):
    tok = tok.lower().replace(",", "")
    return re.sub(r"\s+", " ", tok).strip()


def extract_tokens(text):
    """Return (numbers_and_dates:set, links:set), normalised. Dates are removed before number scan."""
    text = strip_text(text)
    links = {normalise(m) for m in LINK_RE.findall(text)}
    body = LINK_RE.sub(" ", text)  # slugs contain digits; don't count them as numbers
    found = set()
    for rx in DATE_RES[:3]:
        for m in rx.finditer(body):
            found.add(normalise(m.group(0)))
        body = rx.sub(" ", body)
    for m in NUM_RE.finditer(body):
        tok = normalise(m.group(1))
        if re.fullmatch(r"(?:19|20)\d{2}", tok):
            found.add(tok)
        elif re.search(r"\d", tok):
            found.add(tok)
    return found, links


def numeric_part(tok):
    """The digits (with decimals) used for data substring checks."""
    m = re.search(r"\d+(?:\.\d+)?|\d{4}-\d{2}-\d{2}", tok)
    return re.search(r"\d{4}-\d{2}-\d{2}|\d+(?:\.\d+)?", tok).group(0) if m else tok


def count_hedges(text):
    low = strip_text(text).lower()
    return Counter({h: low.count(h) for h in HEDGES if h in low})


def diff_texts(old, new, data_haystack=""):
    old_t, old_l = extract_tokens(old)
    new_t, new_l = extract_tokens(new)
    added = [{"token": t, "found_in_data": numeric_part(t) in data_haystack}
             for t in sorted(new_t - old_t)]
    oh, nh = count_hedges(old), count_hedges(new)
    removed = [{"phrase": h.strip(), "old": oh[h], "new": nh.get(h, 0)}
               for h in HEDGES if nh.get(h, 0) < oh.get(h, 0)]
    return {"added": added, "added_links": sorted(new_l - old_l), "hedges_removed": removed,
            "flags": any(not a["found_in_data"] for a in added) or bool(removed)}


_haystack = None


def data_haystack():
    global _haystack
    if _haystack is None:
        files = list((ROOT / "data").glob("*.csv")) + list((ROOT / "wiki/pages/sources").glob("*.md"))
        _haystack = "\n".join(p.read_text(errors="ignore").replace(",", "") for p in files)
    return _haystack


def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True)


def old_text(ref, path):
    r = git("show", f"{ref}:{path}")
    return r.stdout if r.returncode == 0 else ""


def changed_pages(ref):
    names = git("diff", "--name-only", ref, "--", "wiki/pages").stdout.split()
    names += git("ls-files", "--others", "--exclude-standard", "wiki/pages").stdout.split()
    return sorted({n for n in names if n.endswith(".md")})


def render(path, res):
    out = [f"== {path} =="]
    if res["added"]:
        out.append("  ADDED NUMBERS/DATES:")
        out += [f"    {a['token']}  found_in_data={str(a['found_in_data']).lower()}" for a in res["added"]]
    if res["added_links"]:
        out.append("  ADDED LINKS: " + ", ".join(res["added_links"]))
    if res["hedges_removed"]:
        out.append("  HEDGES REMOVED:")
        out += [f"    '{h['phrase']}' {h['old']} -> {h['new']}" for h in res["hedges_removed"]]
    out.append("  verdict: " + ("FLAGS" if res["flags"] else "clean"))
    return "\n".join(out)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--base", default="HEAD")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("paths", nargs="*")
    args = ap.parse_args(argv)
    paths = args.paths or changed_pages(args.base)
    results = {}
    for p in paths:
        f = ROOT / p if not Path(p).is_absolute() else Path(p)
        rel = str(f.resolve().relative_to(ROOT))
        new = f.read_text() if f.exists() else ""
        results[rel] = diff_texts(old_text(args.base, rel), new, data_haystack())
    if args.json:
        print(json.dumps(results, indent=2))
    else:
        print("\n".join(render(p, r) for p, r in results.items()) or "no changed pages")
    return 1 if any(r["flags"] for r in results.values()) else 0


if __name__ == "__main__":
    sys.exit(main())
