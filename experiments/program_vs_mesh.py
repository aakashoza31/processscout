"""Same parts, two representations: each Sand3D program is checked as a program and again as the
plain mesh it builds (exported to STL, no code, no face tags). The difference isolates what the
program adds: exact-detail checks, features read from the code (lathe features, free-form share)
and locations in the code.

    python program_vs_mesh.py data/cad_val.parquet out_pvm --n 500
"""
import argparse
import json
import os
import random
import sys
import tempfile
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

import trimesh  # noqa: E402

from processscout.runner import build  # noqa: E402
from processscout.scout import scout  # noqa: E402

DETAIL = {"corner_radius", "drill_size", "hole_depth", "thread_standard", "blind_pocket"}


def summary(p):
    rules = {(proc, v["rule"]) for proc, a in p["assessments"].items() if a["applicable"] for v in a["violations"]}
    feas = [x["process"] for x in p["ranking"] if x["feasible"]]
    edits = [x["process"] for x in p["ranking"] if not x["feasible"] and x["after_edits"]]
    traced = sum(1 for a in p["assessments"].values() for v in a["violations"]
                 if v["trace"] and v["trace"][0].get("line") is not None)
    nviol = sum(len(a["violations"]) for a in p["assessments"].values())
    return dict(route=p["route"], top=feas[0] if feas else (edits[0] if edits else None), rules=sorted(rules),
                traced=traced, violations=nviol)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("parquet")
    ap.add_argument("out")
    ap.add_argument("--n", type=int, default=500)
    ap.add_argument("--seed", type=int, default=2026)
    a = ap.parse_args()
    import pyarrow.parquet as pq
    t = pq.read_table(a.parquet, columns=["id", "program"]).to_pandas()
    rows = list(t.itertuples())
    random.Random(a.seed).shuffle(rows)
    os.makedirs(a.out, exist_ok=True)
    done = set()
    path = os.path.join(a.out, "pairs.jsonl")
    if os.path.exists(path):
        done = {json.loads(l)["id"] for l in open(path)}
    tmp = tempfile.mkdtemp()
    with open(path, "a") as fh:
        for row in rows[:a.n]:
            if row.id in done:
                continue
            py = os.path.join(tmp, "prog.py")
            open(py, "w").write(row.program)
            out = dict(id=row.id, parts=[])
            try:
                rp = scout(py, None)
                b = build(py, None)
                if rp["error"] or b.error or len(b.parts) != len(rp["parts"]):
                    out["error"] = rp["error"] or b.error or "part count differs"
                else:
                    for part, pp in zip(b.parts, rp["parts"]):
                        stl = os.path.join(tmp, "part.stl")
                        trimesh.Trimesh(part.vertices, part.faces, process=False).export(stl)
                        rm = scout(stl, None)
                        if rm["error"] or not rm["parts"]:
                            out["parts"].append(dict(name=pp["name"], mesh_error=rm["error"]))
                            continue
                        mp = rm["parts"][0]
                        # the mesh has no material: give it the program part's, so only the representation differs
                        if pp["material"]:
                            rm = scout(stl, None, material_override=pp["grade"] or pp["material"])
                            mp = rm["parts"][0]
                        out["parts"].append(dict(name=pp["name"], program=summary(pp), mesh=summary(mp)))
            except Exception as e:  # noqa: BLE001
                out["error"] = f"{type(e).__name__}: {e}"[:200]
            fh.write(json.dumps(out) + "\n")
            fh.flush()
    report(path)


def report(path):
    rows = [json.loads(l) for l in open(path)]
    pairs = [p for r in rows for p in r["parts"] if "program" in p]
    n = len(pairs)
    same_route = sum(p["program"]["route"] == p["mesh"]["route"] for p in pairs)
    same_top = sum(p["program"]["top"] == p["mesh"]["top"] for p in pairs)
    det_prog = sum(any(r[1] in DETAIL for r in p["program"]["rules"]) for p in pairs)
    det_mesh = sum(any(r[1] in DETAIL for r in p["mesh"]["rules"]) for p in pairs)
    geo = lambda rs: {tuple(r) for r in rs if r[1] not in DETAIL}
    same_geo = sum(geo(p["program"]["rules"]) == geo(p["mesh"]["rules"]) for p in pairs)
    routes = Counter((p["program"]["route"], p["mesh"]["route"]) for p in pairs if p["program"]["route"] != p["mesh"]["route"])
    tops = Counter((p["program"]["top"], p["mesh"]["top"]) for p in pairs if p["program"]["top"] != p["mesh"]["top"])
    tr = sum(p["program"]["traced"] for p in pairs), sum(p["program"]["violations"] for p in pairs)
    s = dict(programs=len(rows), errors=sum(1 for r in rows if r.get("error")), parts=n,
             same_verdict=same_route, same_top_process=same_top, same_geometric_findings=same_geo,
             parts_with_detail_findings_program=det_prog, parts_with_detail_findings_mesh=det_mesh,
             program_violations_traced_to_a_line=f"{tr[0]}/{tr[1]}",
             verdict_changes=routes.most_common(6), top_changes=tops.most_common(8))
    json.dump(s, open(os.path.join(os.path.dirname(path), "summary.json"), "w"), indent=1)
    print(json.dumps(s, indent=1))


if __name__ == "__main__":
    main()
