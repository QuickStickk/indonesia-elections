"""Dissolve regency boundaries into the 84 DPR 2024 districts (derivation class C).

Run: python -m scripts.build_map   (downloads the locked boundary file)
"""
import hashlib
import json
import urllib.request
from pathlib import Path

from shapely.geometry import shape
from shapely.ops import unary_union

from scripts.history_view import province_of
from scripts.map_geometry import assign, svg_path

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / "research-cache" / "boundaries"
SCALE = 1000       # grid units per degree, about 110 m
CLOSE = 0.003      # degrees; closes slivers between neighbouring regencies
TOLERANCE = 0.012  # largest simplification, reduced for small districts
MIN_AREA = 2e-4    # square degrees; smaller islets are not drawn


def _load(name):
    return json.loads((ROOT / "data" / name).read_text(encoding="utf-8"))


def fetch():
    lock = _load("sources/boundaries-2024.lock.json")
    path = CACHE / "adm2.geojson"
    if not path.exists():
        CACHE.mkdir(parents=True, exist_ok=True)
        request = urllib.request.Request(lock["url"], headers={"User-Agent": "election-atlas-build"})
        with urllib.request.urlopen(request, timeout=600) as response:
            path.write_bytes(response.read())
    if hashlib.sha256(path.read_bytes()).hexdigest() != lock["sha256"]:
        raise ValueError(f"{path} does not match the recorded hash")
    return json.loads(path.read_text(encoding="utf-8"))


def outline(geometries):
    """Exterior and hole rings of the dissolved, simplified district."""
    merged = unary_union(geometries).buffer(CLOSE).buffer(-CLOSE)
    west, south, east, north = merged.bounds
    tolerance = min(TOLERANCE, max(east - west, north - south) / 500)
    # A small overlap hides the gaps left by simplifying neighbours separately.
    merged = merged.simplify(tolerance).buffer(tolerance / 2, join_style="mitre")
    polygons = sorted(getattr(merged, "geoms", [merged]), key=lambda p: -p.area)
    kept = polygons[:1] + [p for p in polygons[1:] if p.area >= MIN_AREA]
    return [list(ring.coords) for p in kept
            for ring in (p.exterior, *(i for i in p.interiors if i.envelope.area >= MIN_AREA))]


def main():
    features = {f["properties"]["shapeName"]: f for f in fetch()["features"]}
    districts = assign(_load("mappings/districts-2024.json")["districts"],
                       _load("mappings/region-names-2024.json"), features)
    _write("map.json", features, districts)
    provinces = {}
    for district, regions in districts.items():
        provinces.setdefault(province_of(district), []).extend(regions)
    _write("provinces.json", features, provinces)


def _write(name, features, groups):
    shapes, extent = {}, []
    for district, regions in sorted(groups.items()):
        rings = outline([shape(features[r]["geometry"]).buffer(0) for r in regions])
        lons = [lon for ring in rings for lon, _ in ring]
        lats = [lat for ring in rings for _, lat in ring]
        box = [min(lons), min(lats), max(lons), max(lats)]
        extent.append(box)
        shapes[district] = {"path": svg_path(rings, SCALE), "box": _view(box)}
    whole = [min(b[0] for b in extent), min(b[1] for b in extent),
             max(b[2] for b in extent), max(b[3] for b in extent)]
    value = {"derivation": "C", "viewBox": _view(whole), "districts": shapes}
    out = ROOT / "data" / "dpr-2024" / name
    out.write_text(json.dumps(value, separators=(",", ":"), sort_keys=True) + "\n",
                   encoding="utf-8", newline="\n")
    print(f"{name}: {len(shapes)} shapes, {out.stat().st_size} bytes")


def _view(box):
    west, south, east, north = box
    return [round(west * SCALE), round(-north * SCALE),
            round((east - west) * SCALE), round((north - south) * SCALE)]


if __name__ == "__main__":
    main()
