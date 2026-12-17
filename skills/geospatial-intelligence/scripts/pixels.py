"""Check sampled Landsat 8/9 Collection 2 L2 pixels. Input CSV fields are raw DNs."""
import csv
import json
import sys


def pixel(row):
    """Exclude flagged samples. Reflectance and temperature validity are independent."""
    qa, sat = int(row["QA_PIXEL"]), int(row["QA_RADSAT"])
    if not 0 <= qa <= 65535 or not 0 <= sat <= 65535:
        raise ValueError("QA fields must be unsigned 16-bit values")
    out = {"id": row["id"], "ndvi": None, "celsius": None, "flags": []}
    if qa & 63 or sat:
        out["flags"].append("qa_excluded")
        return out
    red, nir, st = (int(row[k]) for k in ("SR_B4", "SR_B5", "ST_B10"))
    if 7273 <= red <= 43636 and 7273 <= nir <= 43636:
        r, n = red * 0.0000275 - 0.2, nir * 0.0000275 - 0.2
        if n + r > 1e-12:
            out["ndvi"] = (n - r) / (n + r)
    if out["ndvi"] is None:
        out["flags"].append("invalid_reflectance")
    if 293 <= st <= 65535:
        out["celsius"] = st * 0.00341802 + 149 - 273.15
    else:
        out["flags"].append("invalid_temperature")
    return out


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8-sig", newline="") as f:
        print(json.dumps([pixel(row) for row in csv.DictReader(f)], allow_nan=False))
