"""Census of the Sand3D repository programs: route per part, per unique part, timings."""
import json
import os
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from processscout.scout import scout, dump  # noqa: E402

REPO = os.environ.get("S3D_REPO", "sand3d")  # a clone of github.com/Sandflow-ai/sand3d
PROGRAMS = {"programs/weight_stack.py": ["weight_stack"], "programs/tufted_chair.py": ["tufted_chair"],
            "programs/cutlery.py": ["spoon", "fork"], "programs/washing_machine.py": ["washer"],
            "docs/examples/bracket.py": ["bracket"], "docs/examples/lamp.py": ["lamp"],
            "docs/examples/rack.py": ["rack"], "docs/examples/chair.py": ["chair"], "docs/examples/gate.py": ["gate"]}


def main(out):
    os.makedirs(out, exist_ok=True)
    rows = []
    for rel, entries in PROGRAMS.items():
        for e in entries:
            r = scout(os.path.join(REPO, rel), e)
            dump(r, f"{out}/{os.path.basename(rel)[:-3]}.{e}.json")
            seen = set()
            for p in r["parts"]:
                top = next((x["process"] for x in p["ranking"] if x["feasible"]), None)
                rows.append(dict(program=f"{os.path.basename(rel)[:-3]}.{e}", part=p["name"], material=p["material"],
                                 family=p["family"], route=p["route"], top=top, geometry=p["geometry"],
                                 first=p["geometry"] not in seen, seconds=p["seconds"],
                                 tris=p["measures"]["n_tris"]))
                seen.add(p["geometry"])
            print(f"{rel}::{e} parts={r['n_parts']} unique={r['n_unique']} {r['seconds']}s err={r['error']}")
    json.dump(rows, open(f"{out}/census_rows.json", "w"), indent=1)
    uniq = [r for r in rows if r["first"]]
    print("parts", len(rows), "unique", len(uniq))
    print("routes (all)", Counter(r["route"] for r in rows))
    print("routes (unique)", Counter(r["route"] for r in uniq))
    print("declared material", sum(r["material"] is not None for r in rows))
    print("top process (unique, as-is)", Counter(r["top"] for r in uniq))
    print("seconds total", round(sum(r["seconds"] for r in rows), 1))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "experiments/out_census")
