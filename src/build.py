"""Rebuild index.html from src/template.html and the pre-projected map data in src/geo/.

Map data: Natural Earth 1:110m and 1:50m land (public domain), projected with Equal Earth
(world) and a scaled equirectangular projection (Europe detail). Run from the repo root:
    python3 src/build.py
"""
import json, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
s = (root / "src/template.html").read_text(encoding="utf-8")
w = json.loads((root / "src/geo/atlas_geo.json").read_text())
e = json.loads((root / "src/geo/europe_geo.json").read_text())
for key, val in [("__GRAT__", w["grat"]), ("__LAND__", w["land"]), ("__EULAND__", e["land"]),
                 ("__CITYGEO__", json.dumps(w["cities"])), ("__EUGEO__", json.dumps(e["cities"]))]:
    assert key in s, key
    s = s.replace(key, val)
(root / "index.html").write_text(s, encoding="utf-8")
print("index.html rebuilt")
