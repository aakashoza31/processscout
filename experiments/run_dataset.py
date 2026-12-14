"""Run ProcessScout over Sand3D dataset programs, one isolated subprocess per program.

    python experiments/run_dataset.py META.json OUT.jsonl [--workers 2] [--timeout 90]

META.json: [{id, file, source, family, f_score}, ...]. Each program runs in its own
`python -I` process with a timeout; a crash or timeout is recorded, not fatal.
"""
import argparse
import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CHILD = r'''
import sys, json
sys.path.insert(0, sys.argv[1])
from processscout.scout import scout
r = scout(sys.argv[2], None)
out = dict(error=r["error"], seconds=r["seconds"], n_parts=r["n_parts"], n_unique=r["n_unique"], parts=[])
for p in r["parts"]:
    m = p["measures"]
    feas = [x["process"] for x in p["ranking"] if x["feasible"]]
    edits = [x["process"] for x in p["ranking"] if not x["feasible"] and x["after_edits"]]
    viol = {}
    for proc, a in p["assessments"].items():
        if a["applicable"]:
            viol[proc] = [dict(rule=v["rule"], severity=v["severity"], fixable=v["fixable"],
                               top=(v["trace"][0].get("verb"), v["trace"][0].get("line")) if v["trace"] else None,
                               params=sorted((v["trace"][0].get("params") or {}).keys()) if v["trace"] else [])
                          for v in a["violations"]]
    out["parts"].append(dict(name=p["name"], material=p["material"], route=p["route"], feasible=feas,
                             after_edits=edits, top=feas[0] if feas else (edits[0] if edits else None),
                             watertight=m["watertight"], bbox=m["bbox"], volume=m["volume"], t_min=m["t_min"],
                             t_med=m["t_med"], axisym=m["axisym"], prism=m["prism"], undercut=m["undercut"],
                             inaccessible=m["inaccessible"], n_tris=m["n_tris"], violations=viol))
print("@@RESULT " + json.dumps(out, default=str))
'''


def run_one(item, timeout):
    try:
        cp = subprocess.run([sys.executable, "-I", "-c", CHILD, ROOT, item["file"]], capture_output=True,
                            text=True, timeout=timeout, cwd="/tmp")
        line = next((l for l in cp.stdout.splitlines() if l.startswith("@@RESULT ")), None)
        if line is None:
            res = dict(error="crash: " + (cp.stderr.strip().splitlines() or ["?"])[-1][:300], parts=[])
        else:
            res = json.loads(line[len("@@RESULT "):])
    except subprocess.TimeoutExpired:
        res = dict(error=f"timeout {timeout}s", parts=[])
    res.update({k: item[k] for k in ("id", "source", "family", "f_score")})
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("meta")
    ap.add_argument("out")
    ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--timeout", type=int, default=90)
    ap.add_argument("--limit", type=int, default=0)
    a = ap.parse_args()
    items = json.load(open(a.meta))
    if a.limit:
        items = items[:a.limit]
    done = set()
    if os.path.exists(a.out):
        done = {json.loads(l)["id"] for l in open(a.out)}
    todo = [i for i in items if i["id"] not in done]
    with open(a.out, "a") as f, ThreadPoolExecutor(a.workers) as ex:
        for n, res in enumerate(ex.map(lambda i: run_one(i, a.timeout), todo), 1):
            f.write(json.dumps(res) + "\n")
            f.flush()
            if n % 50 == 0:
                print(f"{n + len(done)}/{len(items)}", flush=True)


if __name__ == "__main__":
    main()
