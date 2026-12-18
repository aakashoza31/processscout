"""Amendment 1 to PREREGISTRATION_v2: re-key the same 50 parts with a stated material and quantity.

The first v0.7.0 key (blind_key_v070.json) was made with no material, so every material family was
allowed; raters would be told a material. To compare like with like, every part is now checked with
the same stated material and quantity, which raters will also be told:

    material: aluminium_6061     quantity: 100

None of the 50 programs declares a material, so no per-part choice is needed. Writes
blind_manifest_v070b.json (id, part, material, quantity) and blind_key_v070b.json (the answers),
and prints the SHA-256 of both. The old key is kept unchanged.

    python experiments/validation/make_key_v070b.py /path/to/sand3d-cad/validation.parquet
"""
import hashlib
import json
import os
import sys
import tempfile

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
from processscout.scout import scout  # noqa: E402

MATERIAL, QTY = "aluminium_6061", 100


def main(parquet):
    old = json.load(open(os.path.join(HERE, "blind_key_v070.json")))
    df = pd.read_parquet(parquet).set_index("id")
    tmp = tempfile.mkdtemp()
    manifest, key = [], []
    for e in old:
        py = os.path.join(tmp, "part.py")
        open(py, "w").write(df.loc[e["id"], "program"])
        r = scout(py, None, material_override=MATERIAL, qty=QTY)
        p = next(q for q in r["parts"] if q["name"] == e["name"])
        v = p["verdict"]
        manifest.append(dict(n=e["n"], id=e["id"], name=e["name"], material=MATERIAL, quantity=QTY))
        key.append(dict(n=e["n"], id=e["id"], name=e["name"], material=MATERIAL, quantity=QTY,
                        top=([x["process"] for x in p["ranking"] if x["feasible"]]
                             + [x["process"] for x in p["ranking"] if x["after_edits"]] + [None])[0],
                        route=p["route"], makeable_now_any=v["makeable_now_any"],
                        makeable_now_conventional=v["makeable_now_conventional"],
                        feasible=v["processes_now"], after_edits=v["processes_after_edits"]))
    for name, obj in (("blind_manifest_v070b.json", manifest), ("blind_key_v070b.json", key)):
        path = os.path.join(HERE, name)
        json.dump(obj, open(path, "w"), indent=1)
        print(name, hashlib.sha256(open(path, "rb").read()).hexdigest())


if __name__ == "__main__":
    main(sys.argv[1])
