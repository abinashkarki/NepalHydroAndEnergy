#!/usr/bin/env python3
"""Build a per-page metadata file for the explorer:
- title, category, subcategory (inferred), tags
- cleaned plain-text body, headings, first-paragraph excerpt
- token list (lowercased, deduped, no stopwords) for BM25 scoring

Output: wiki/explorer/shared/wiki-page-meta.json
"""
from __future__ import annotations
import json
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import plant_classify  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
WIKI_PAGES = ROOT / "wiki" / "pages"
OUT = ROOT / "wiki" / "explorer" / "shared" / "wiki-page-meta.json"

CATEGORIES = ["sources", "entities", "concepts", "syntheses", "claims", "data", "interventions"]

# Light English stopword list -- enough for BM25 over a focused KB.
STOPWORDS = set("""
a an the and or but if else for of in on at to from by with as is are was were be been being have has had do does did
not no nor so very can could should would may might must will shall this that these those it its i you he she they we
us them his her him their our your my me one two three some any all most more less than then also too here there when where why how
which what who whom whose into onto over under between within across about against amongst per via while during after before since until
also although still yet only just even ever never really often always sometimes maybe perhaps because however therefore thus hence such
each both either neither many few several other another same different new old high low big small large great good bad first second next last
own out up down off above below near far inside outside through throughout off through s t d m re ve ll
""".split())

TITLE_RE = re.compile(r"^title:\s*(.+?)\s*$", re.MULTILINE)
TAGS_RE = re.compile(r"^tags:\s*\[(.+?)\]\s*$", re.MULTILINE)
TYPE_RE = re.compile(r"^type:\s*(.+?)\s*$", re.MULTILINE)
IMAGES_BLOCK_RE = re.compile(r"^images:\s*\n((?:\s+-\s.*\n?|\s{2,}.*\n?)+)", re.MULTILINE)
IMAGE_ITEM_RE = re.compile(r"-\s*src\s*:\s*(\S+)")
GENERATOR_RE = re.compile(r"^generator:\s*(.+?)\s*$", re.MULTILINE)
PAGE_QUALITY_RE = re.compile(r"^page_quality:\s*(.+?)\s*$", re.MULTILINE)
MATURITY_RE = re.compile(r"^maturity:\s*(.+?)\s*$", re.MULTILINE)
EXCERPT_RE = re.compile(r"^excerpt:\s*(.+?)\s*$", re.MULTILINE)
UPDATED_RE = re.compile(r"^updated:\s*(.+?)\s*$", re.MULTILINE)
REVIEWED_RE = re.compile(r"^reviewed:\s*(.+?)\s*$", re.MULTILINE)
REVIEW_DUE_RE = re.compile(r"^review_due:\s*(.+?)\s*$", re.MULTILINE)
AS_OF_RE = re.compile(r"^as_of:\s*(.+?)\s*$", re.MULTILINE)
VERIFIED_ON_RE = re.compile(r"^verified_on:\s*(.+?)\s*$", re.MULTILINE)
SUPERSEDED_RE = re.compile(r"<!--\s*superseded-by:\s*(\S+)\s*-->")
HEADING_RE = re.compile(r"^#{1,4}\s+(.+?)\s*$", re.MULTILINE)
WIKILINK_RE = re.compile(r"\[\[([^\]|]+?)(?:\|[^\]]+)?\]\]")
MD_LINK_RE = re.compile(r"\[([^\]]+)\]\([^)]+\)")
INLINE_CODE_RE = re.compile(r"`[^`]+`")
HTML_RE = re.compile(r"<[^>]+>")
TOKEN_RE = re.compile(r"[a-z0-9][a-z0-9\-_/]+")
TOKEN_SPLIT_RE = re.compile(r"[-_/]+")


def split_frontmatter(text: str) -> tuple[str, str]:
    if not text.startswith("---"):
        return "", text
    end = text.find("\n---", 4)
    if end == -1:
        return "", text
    return text[4:end].strip(), text[end + 4 :].lstrip("\n")


def clean_body(body: str) -> str:
    """Strip markdown formatting to plain text suitable for snippet display + tokenization."""
    body = WIKILINK_RE.sub(r"\1", body)
    body = MD_LINK_RE.sub(r"\1", body)
    body = INLINE_CODE_RE.sub(" ", body)
    body = HTML_RE.sub(" ", body)
    body = re.sub(r"^[#>*\-+|]\s*", "", body, flags=re.MULTILINE)
    body = re.sub(r"\*\*?", "", body)
    body = re.sub(r"\s+", " ", body).strip()
    return body


def first_paragraph(body: str) -> str:
    body = WIKILINK_RE.sub(r"\1", body)
    body = MD_LINK_RE.sub(r"\1", body)
    paras = [p.strip() for p in re.split(r"\n\n+", body) if p.strip()]
    for p in paras:
        if (
            p.startswith("#")
            or p.startswith("---")
            or p.startswith("|")
            or p.startswith("<!--")
            or p.startswith("> [!")
            or p.startswith("![")
        ):
            continue
        return clean_body(p)[:280]
    return ""


def frontmatter_scalar(match: re.Match[str] | None) -> str:
    """Return a tolerant single-line frontmatter scalar.

    The legacy corpus is intentionally parsed without requiring every page to be
    valid YAML. This keeps index generation compatible with older unquoted
    titles while still allowing curated fields such as ``excerpt`` and
    ``maturity`` to drive the public explorer.
    """
    if not match:
        return ""
    return match.group(1).strip().strip('"').strip("'").strip()


def public_maturity(explicit: str, page_quality: str, is_stub: bool) -> str:
    allowed = {"verified-core", "working-page", "registry-record"}
    if explicit in allowed:
        return explicit
    if page_quality == "flagship":
        return "verified-core"
    if page_quality == "record" or is_stub:
        return "registry-record"
    return "working-page"


def is_search_token(token: str) -> bool:
    return token not in STOPWORDS and (len(token) > 2 or token.isdigit())


def tokenize(text: str) -> list[str]:
    tokens: list[str] = []
    for raw in TOKEN_RE.findall(text.lower()):
        if is_search_token(raw):
            tokens.append(raw)
        for part in TOKEN_SPLIT_RE.split(raw):
            if part != raw and is_search_token(part):
                tokens.append(part)
    return tokens


def infer_subcategory(slug: str, category: str, tags: list[str]) -> str:
    """For entities only -- assign a sub-bucket so the nav can show structure."""
    if category != "entities":
        return ""
    s = slug.lower()
    tagset = {t.strip().lower() for t in tags}
    if s.endswith("-basin") or "basin" in tagset:
        return "basins"
    if any(t in tagset for t in ["institution", "agency", "regulator", "utility"]):
        return "institutions"
    if s in {"nea", "wecs"} or "nea" in s or "wecs" in s or "ministry" in s:
        return "institutions"
    if "trade-route" in s or "interconnection" in s or "trade" in tagset or "geopolitics" in tagset or "treaty" in tagset:
        return "geopolitics"
    if "model" in s or s.startswith("bhutan-") or s.startswith("india-") or s.startswith("bangladesh-"):
        return "geopolitics"
    if "profile" in s or "profile" in tagset:
        return "profiles"
    if any(t in tagset for t in ["project", "hydropower", "storage", "cascade"]) or "project" in s or "storage" in s or "cascade" in s or "hydropower" in s:
        return "projects"
    return "other"


def parse_tags(fm: str) -> list[str]:
    m = TAGS_RE.search(fm)
    if not m:
        return []
    raw = m.group(1)
    return [t.strip().strip('"').strip("'") for t in raw.split(",") if t.strip()]


def main() -> None:
    specs_rows = plant_classify.load_slug_rows(ROOT / "data" / "project_specs.csv")
    solar_rows = plant_classify.load_slug_rows(ROOT / "data" / "solar_project_specs.csv")
    pages: list[dict] = []
    df: Counter[str] = Counter()  # document frequency for IDF

    for cat in CATEGORIES:
        d = WIKI_PAGES / cat
        if not d.exists():
            continue
        for md in sorted(d.glob("*.md")):
            slug = md.stem
            text = md.read_text(encoding="utf-8")
            fm, body = split_frontmatter(text)
            title_m = TITLE_RE.search(fm)
            type_m = TYPE_RE.search(fm)
            tags = parse_tags(fm)
            headings = HEADING_RE.findall(body)
            cleaned = clean_body(body)
            explicit_excerpt = frontmatter_scalar(EXCERPT_RE.search(fm))
            excerpt = (explicit_excerpt or first_paragraph(body))[:280]
            tokens = tokenize(f"{frontmatter_scalar(title_m) or slug} {' '.join(tags)} {' '.join(headings)} {cleaned}")
            unique = sorted(set(tokens))
            for t in unique:
                df[t] += 1
            img_block_m = IMAGES_BLOCK_RE.search(fm)
            image_count = 0
            if img_block_m:
                image_count = len(IMAGE_ITEM_RE.findall(img_block_m.group(1)))
            gen_m = GENERATOR_RE.search(fm)
            pq_m = PAGE_QUALITY_RE.search(fm)
            maturity_m = MATURITY_RE.search(fm)
            up_m = UPDATED_RE.search(fm)
            reviewed_m = REVIEWED_RE.search(fm)
            review_due_m = REVIEW_DUE_RE.search(fm)
            as_of_m = AS_OF_RE.search(fm)
            verified_on_m = VERIFIED_ON_RE.search(fm)
            sup_m = SUPERSEDED_RE.search(body)
            page_quality = (pq_m.group(1).strip() if pq_m else
                            "record" if (gen_m and gen_m.group(1).strip() == "auto-stub") else
                            "")
            is_stub = (gen_m.group(1).strip() == "auto-stub") if gen_m else False
            maturity = public_maturity(frontmatter_scalar(maturity_m), page_quality, is_stub)
            plant_class, plant_status = "", ""
            if cat == "entities":
                is_plant = slug in specs_rows or slug in solar_rows or "project" in tags
                if is_plant:
                    plant_class = plant_classify.derive_plant_class(
                        slug, tags, specs_rows.get(slug), solar_rows.get(slug))
                    plant_status = plant_classify.derive_status(
                        tags, specs_rows.get(slug), solar_rows.get(slug))
            pages.append({
                "slug": slug,
                "title": frontmatter_scalar(title_m) or slug,
                "category": cat,
                "type": type_m.group(1).strip() if type_m else cat[:-1] if cat.endswith("s") else cat,
                "subcategory": infer_subcategory(slug, cat, tags),
                "tags": tags,
                "headings": headings,
                "excerpt": excerpt,
                "body_text": cleaned,
                "token_freq": dict(Counter(tokens)),
                "image_count": image_count,
                "is_stub": is_stub,
                "page_quality": page_quality,
                "maturity": maturity,
                "generator": gen_m.group(1).strip() if gen_m else "",
                "updated": up_m.group(1).strip() if up_m else None,
                "reviewed": frontmatter_scalar(reviewed_m) or None,
                "review_due": frontmatter_scalar(review_due_m) or None,
                "as_of": frontmatter_scalar(as_of_m) or None,
                "verified_on": frontmatter_scalar(verified_on_m) or None,
                "superseded_by": sup_m.group(1).strip() if sup_m else None,
                "plant_class": plant_class or None,
                "plant_status": plant_status or None,
            })

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({
        "pages": pages,
        "doc_freq": dict(df),
        "total_pages": len(pages),
    }, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)} ({len(pages)} pages, {len(df)} unique tokens)")
    # Quick subcategory report.
    sub = Counter(p["subcategory"] for p in pages if p["category"] == "entities")
    print(f"  entities subcategories: {dict(sub)}")

    # Write slim version for explorer startup — slug-indexed, ~50KB not ~2MB.
    slim = {}
    for p in pages:
        entry = {
            "t": p["title"],
            "c": p["category"],
            "e": p["excerpt"],
            "g": p["tags"],
            "s": p["is_stub"],
            "q": p["page_quality"],
            "m": p["maturity"],
            "u": p["updated"],
            "r": p["reviewed"],
            "d": p["review_due"],
            "a": p["as_of"],
            "v": p["verified_on"],
            "b": p["superseded_by"],
            "sc": p.get("subcategory", ""),
            "pc": p.get("plant_class"),
            "ps": p.get("plant_status"),
        }
        # Strip None values and empty strings to save bytes
        slim[p["slug"]] = {k: v for k, v in entry.items() if v is not None and v != ""}
    slim_out = OUT.parent / "wiki-page-meta-slim.json"
    slim_out.write_text(json.dumps(slim, separators=(",", ":"), ensure_ascii=False), encoding="utf-8")
    print(f"wrote {slim_out.relative_to(ROOT)} ({len(slim)} slugs, {slim_out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
