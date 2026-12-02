#!/usr/bin/env python3
"""Plant class and status derivation shared by the plant-page block renderer
and the explorer page-metadata builder.

``plant_class`` is read from ``data/project_specs.csv`` when that column exists
and is filled (Phase 0 adds it). Otherwise it is derived from status,
``project_type`` and page tags so the explorer and the page blocks degrade
gracefully on a checkout that predates the schema change.

Classes: hydro-operating | hydro-pipeline | storage-candidate |
storage-operating | umbrella | solar
"""
from __future__ import annotations

import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from gen_wiki_stubs import status_human, status_normalized  # noqa: E402  (reuse, do not duplicate)

PLANT_CLASSES = (
    "hydro-operating",
    "hydro-pipeline",
    "storage-candidate",
    "storage-operating",
    "umbrella",
    "solar",
)

PLANT_CLASS_LABEL = {
    "hydro-operating": "Hydro · operating",
    "hydro-pipeline": "Hydro · pipeline",
    "storage-candidate": "Storage · candidate",
    "storage-operating": "Storage · operating",
    "umbrella": "Umbrella / cascade",
    "solar": "Solar",
}

# Status words used by solar rows that the hydro normaliser does not know.
_EXTRA_STATUS_LABEL = {"planned": "Planned"}


def norm_status(raw: str | None) -> str:
    s = status_normalized(raw)
    return s or ""


def status_label(code: str | None) -> str:
    code = (code or "").strip().lower()
    if not code:
        return ""
    return _EXTRA_STATUS_LABEL.get(code) or status_human(code)


def _is_storage(specs_row: dict, tags: set[str]) -> bool:
    ptype = (specs_row.get("project_type") or "").lower()
    return "storage" in ptype or "pumped" in ptype or "storage" in tags


def derive_status(tags: list[str], specs_row: dict | None, solar_row: dict | None) -> str:
    """Normalised status code from the curated row, else page tags."""
    if specs_row and specs_row.get("status"):
        return norm_status(specs_row["status"])
    if solar_row and solar_row.get("status"):
        return norm_status(solar_row["status"]) or solar_row["status"].strip().lower()
    for t in tags:
        n = status_normalized(t)
        if n in {"operating", "out-of-service", "under-construction", "licensed", "survey", "pre-construction",
                 "stalled", "cancelled", "conceptual"} and t.lower().strip() == n:
            return n
    return ""


def derive_plant_class(
    slug: str,
    tags: list[str],
    specs_row: dict | None,
    solar_row: dict | None,
) -> str:
    """Return the plant class, or "" when it cannot be established."""
    specs_row = specs_row or {}
    declared = (specs_row.get("plant_class") or "").strip().lower()
    if declared in PLANT_CLASSES:
        return declared
    tagset = {t.lower().strip() for t in tags}
    if solar_row is not None:
        return "solar"
    if "solar" in tagset and "project" not in tagset:
        return "solar"
    if slug.endswith("-cascade") or "cascade" in tagset or "umbrella" in tagset:
        return "umbrella"
    status = derive_status(tags, specs_row, None)
    if not status:
        return ""
    storage = _is_storage(specs_row, tagset)
    if status in {"operating", "out-of-service"}:
        return "storage-operating" if storage else "hydro-operating"
    if status == "cancelled":
        return ""
    return "storage-candidate" if storage else "hydro-pipeline"


def load_slug_rows(path: Path) -> dict[str, dict]:
    """{slug: row} for a specs-style CSV; missing file gives {}."""
    if not path.exists():
        return {}
    with path.open(newline="", encoding="utf-8-sig") as fh:
        return {
            (r.get("slug") or "").strip(): {k.strip(): (v or "").strip() for k, v in r.items() if k}
            for r in csv.DictReader(fh)
            if (r.get("slug") or "").strip()
        }
