"""Hydropower status classification shared by the Python build tools.

This is a port of ``normalizeHydropowerStatus`` / ``hydropowerStatusClass`` in
``wiki/explorer/shared/leaflet-init.js``. The explorer computes
``hydropower_status_class`` at runtime; it is not stored in the GeoJSON. Any
Python code that filters the hydropower layers, or picks which layer a page
binding should switch on, must use this module so it agrees with the map.
Keep the two implementations in sync.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DISPLAY_POINTS = ROOT / "data" / "processed" / "maps" / "hydropower_project_display_points.geojson"

STATUS_CLASS_FIELD = "hydropower_status_class"

# Manifest layer key for each runtime status class.
LAYER_FOR_CLASS = {
    "operating": "hydropower_operating",
    "licensed": "hydropower_construction",
    "under-construction": "hydropower_verified_construction",
    "survey": "hydropower_survey",
    "cancelled": "hydropower_cancelled",
}
HYDROPOWER_STATUS_LAYERS = frozenset(LAYER_FOR_CLASS.values())


def normalize_status(raw: object) -> str:
    text = str(raw or "").lower()
    if "pre-construction" in text or "pre construction" in text:
        return "pre-construction"
    if "stalled" in text:
        return "stalled"
    if "cancelled" in text or "canceled" in text or "abandoned" in text:
        return "cancelled"
    if "conceptual" in text:
        return "conceptual"
    if any(k in text for k in ("survey", "planned", "proposed", "tender", "pre-ppa", "radar")):
        return "survey"
    if "operation" in text or "operating" in text:
        return "operating"
    if "construction" in text:
        return "under-construction"
    if "generation" in text or "licence" in text or "license" in text:
        return "licensed"
    return ""


def status_class(props: dict | None) -> str:
    props = props or {}
    curated = normalize_status(props.get("delivery_status") or props.get("status"))
    if curated:
        return curated if curated in ("operating", "under-construction", "cancelled") else "survey"
    if normalize_status(props.get("doed_delivery_status")) == "operating":
        return "operating"
    official = normalize_status(props.get("doed_primary_category"))
    if official in ("licensed", "cancelled"):
        return official
    fallback = normalize_status(props.get("license_type") or props.get("category"))
    if fallback in ("operating", "licensed", "cancelled"):
        return fallback
    return "survey"


def layer_for_props(props: dict | None) -> str:
    return LAYER_FOR_CLASS[status_class(props)]


def load_display_points(path: Path = DISPLAY_POINTS) -> list[dict]:
    return json.loads(path.read_text(encoding="utf-8")).get("features", [])


def _match(feature_props: dict, match: dict) -> bool:
    return str(feature_props.get(match.get("field"))) == str(match.get("value"))


def expected_hydropower_layers(binding: dict, display_points: list[dict]) -> list[str]:
    """Status layers on which this binding's hydropower_points features are drawn."""
    out: list[str] = []
    for feature in binding.get("features") or []:
        match = feature.get("match")
        if feature.get("layer") != "hydropower_points" or not match:
            continue
        for ft in display_points:
            props = ft.get("properties") or {}
            if _match(props, match):
                layer = layer_for_props(props)
                if layer not in out:
                    out.append(layer)
    return out


def reconcile_layers_on(binding: dict, display_points: list[dict]) -> list[str] | None:
    """Return the corrected ``layers_on`` for a project binding.

    Hydropower status layers that do not hold the bound project are dropped and
    the layer(s) that do are added in their place. Returns ``None`` when the
    binding is not a project page or matches no hydropower point, i.e. when
    there is nothing to reconcile.
    """
    if binding.get("category") != "project":
        return None
    expected = expected_hydropower_layers(binding, display_points)
    if not expected:
        return None
    current = list(binding.get("layers_on") or [])
    if not current:
        current = ["country_outline", "tributaries"]
    out: list[str] = []
    inserted = False
    for key in current:
        if key in HYDROPOWER_STATUS_LAYERS:
            if not inserted:
                out.extend(k for k in expected if k not in out)
                inserted = True
            continue
        if key not in out:
            out.append(key)
    if not inserted:
        anchor = out.index("tributaries") + 1 if "tributaries" in out else len(out)
        out[anchor:anchor] = [k for k in expected if k not in out]
    return out
