#!/usr/bin/env python3
"""Derive which registry hydropower plants sit downstream of each ICIMOD lake.

Method (river-network-derived, indicative only; not a flood-routing model):

1. Snap each lake (lat/lon from data/glof_dangerous_lakes.csv) to the nearest
   HydroRIVERS v10 reach within SNAP_M.
2. Walk the reach graph downstream (NEXT_DOWN) until TRACE_KM of river length.
3. A plant is "downstream" when its registry display point (the map builder's
   river-aligned project point, data/processed/maps/hydropower_project_display_points.geojson)
   has, as its nearest HydroRIVERS reach, one of the traced reaches (excluding
   the snap reach itself, which may lie upstream of the lake outlet).
4. Display-point names map to wiki slugs only by the repo's exact-name rule
   (slugified name plus reviewed aliases) and only slugs present in
   data/project_specs.csv are kept.

Writes ``downstream_hydro_exposure`` (``;``-list of slugs), ``exposure_basis``
(= river-network-derived) and ``exposure_source`` into the lake CSV for lakes
that have no source-stated list. Needs ``pyshp``, ``shapely`` and ``pyproj`` and
the gitignored HydroRIVERS shapefile under data/raw/maps/hydrorivers/.

  python3 scripts/derive_glof_downstream_exposure.py [--write]
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

SHP_CANDIDATES = [
    ROOT / "data/raw/maps/hydrorivers/HydroRIVERS_v10_as_shp/HydroRIVERS_v10_as.shp",
    Path("/Users/hi/projects/nepalEnergy/data/raw/maps/hydrorivers/HydroRIVERS_v10_as_shp/HydroRIVERS_v10_as.shp"),
]
LAKES = ROOT / "data/glof_dangerous_lakes.csv"
POINTS = ROOT / "data/processed/maps/hydropower_project_display_points.geojson"
SPECS = ROOT / "data/project_specs.csv"
ALIASES = ROOT / "wiki/explorer/shared/hydropower-slug-aliases.json"

BBOX = [79.5, 26.0, 89.0, 30.8]
SNAP_M = 3000.0
TRACE_KM = 150.0
PLANT_SNAP_M = 1500.0
SOURCE_TEXT = ("HydroRIVERS v10 reach trace, 150 km downstream of the lake; indicative, not a flood-routing model "
               "(scripts/derive_glof_downstream_exposure.py)")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    import shapefile
    from pyproj import Transformer
    from shapely.geometry import LineString, Point
    from shapely.strtree import STRtree
    import gen_wiki_stubs as gws

    shp = next((p for p in SHP_CANDIDATES if p.exists()), None)
    if not shp:
        print("HydroRIVERS shapefile not found", file=sys.stderr)
        return 1
    tf = Transformer.from_crs("EPSG:4326", "EPSG:32645", always_xy=True)
    reaches: dict[int, dict] = {}
    geoms: list[LineString] = []
    ids: list[int] = []
    sf = shapefile.Reader(str(shp))
    fields = [f[0] for f in sf.fields[1:]]
    for sr in sf.iterShapeRecords(bbox=BBOX):
        rec = dict(zip(fields, sr.record))
        pts = [tf.transform(x, y) for x, y in sr.shape.points]
        if len(pts) < 2:
            continue
        g = LineString(pts)
        rid = int(rec["HYRIV_ID"])
        reaches[rid] = {"next": int(rec["NEXT_DOWN"]), "len_km": float(rec["LENGTH_KM"]), "up": float(rec["UPLAND_SKM"])}
        geoms.append(g)
        ids.append(rid)
    tree = STRtree(geoms)
    print(f"{len(ids)} reaches loaded", file=sys.stderr)

    def nearest(pt: Point, max_m: float):
        idxs = tree.query(pt.buffer(max_m))
        best = None
        for i in idxs:
            d = geoms[i].distance(pt)
            if d <= max_m and (best is None or d < best[0] - 1e-6 or (abs(d - best[0]) <= 1e-6 and reaches[ids[i]]["up"] > reaches[best[1]]["up"])):
                best = (d, ids[i])
        return best

    specs = {r["slug"] for r in csv.DictReader(SPECS.open(encoding="utf-8-sig")) if r.get("slug")}
    aliases = json.loads(ALIASES.read_text(encoding="utf-8")) if ALIASES.exists() else {}
    plant_reach: dict[int, set[str]] = {}
    for f in json.loads(POINTS.read_text(encoding="utf-8"))["features"]:
        name = f["properties"].get("project", "")
        slug = gws.slugify(gws.clean_project_name(name))
        slug = aliases.get(slug, slug)
        if slug not in specs:
            continue
        x, y = tf.transform(*f["geometry"]["coordinates"][:2])
        hit = nearest(Point(x, y), PLANT_SNAP_M)
        if hit:
            plant_reach.setdefault(hit[1], set()).add(slug)

    rows = list(csv.DictReader(LAKES.open(newline="", encoding="utf-8-sig")))
    fieldnames = list(rows[0].keys())
    for col in ("exposure_basis", "exposure_source"):
        if col not in fieldnames:
            fieldnames.append(col)
    total = 0
    for r in rows:
        if r.get("exposure_basis") == "stated-by-source":
            continue
        x, y = tf.transform(float(r["longitude"]), float(r["latitude"]))
        hit = nearest(Point(x, y), SNAP_M)
        slugs: list[str] = []
        if hit:
            rid, km = hit[1], 0.0
            first = rid
            seen = set()
            while rid and rid in reaches and rid not in seen and km <= TRACE_KM:
                seen.add(rid)
                if rid != first:
                    slugs += sorted(s for s in plant_reach.get(rid, ()) if s not in slugs)
                km += reaches[rid]["len_km"]
                rid = reaches[rid]["next"]
        r["downstream_hydro_exposure"] = ";".join(slugs)
        r["exposure_basis"] = "river-network-derived" if slugs else ""
        r["exposure_source"] = SOURCE_TEXT if slugs else ""
        total += len(slugs)
        print(f"{r['lake_id']} {r['lake_name'] or '(unnamed)'} {r['sub_basin']}: snap={'%.0f m' % hit[0] if hit else 'none'} -> {slugs}")
    if args.write:
        with LAKES.open("w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=fieldnames, lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
    print(f"{total} lake->plant links", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
