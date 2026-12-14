"""Census: run every program in its own isolated subprocess (a crash or a hang is recorded,
never fatal), append one JSON line per program, and summarise."""
from __future__ import annotations

import json
import os
import subprocess
import sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor

PKG_PARENT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CHILD = r'''
import sys, json
sys.path.insert(0, sys.argv[1])
from processscout import config
from processscout.scout import scout
th = config.apply(config.load(sys.argv[3] or None))
r = scout(sys.argv[2], None, thresholds=th)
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


def run_one(item, timeout, config_path):
    try:
        cp = subprocess.run([sys.executable, "-I", "-c", CHILD, PKG_PARENT, item["file"], config_path or ""],
                            capture_output=True, text=True, timeout=timeout, cwd="/tmp" if os.path.isdir("/tmp") else None)
        line = next((l for l in cp.stdout.splitlines() if l.startswith("@@RESULT ")), None)
        if line is None:
            res = dict(error="crash: " + (cp.stderr.strip().splitlines() or ["?"])[-1][:300], parts=[])
        else:
            res = json.loads(line[len("@@RESULT "):])
    except subprocess.TimeoutExpired:
        res = dict(error=f"timeout {timeout}s", parts=[])
    res["id"] = item["id"]
    return res


def summarise(rows):
    parts = [p for r in rows for p in r["parts"]]
    viol = [v for p in parts for vs in p["violations"].values() for v in vs]
    hard = Counter((proc, v["rule"]) for p in parts for proc, vs in p["violations"].items()
                   for v in vs if v["severity"] == "hard" and proc == p["top"])
    return dict(programs=len(rows), failed=sum(bool(r.get("error")) for r in rows), parts=len(parts),
                routes=dict(Counter(p["route"] for p in parts)),
                top_process=dict(Counter(p["top"] or "none" for p in parts).most_common()),
                blocking_on_top_process=[dict(process=k[0], rule=k[1], parts=n) for k, n in hard.most_common(10)],
                violations=len(viol), traced=sum(bool(v["top"]) for v in viol))


def run(items, out, workers=2, timeout=90, config_path=None):
    path = os.path.join(out, "parts.jsonl")
    done = {json.loads(l)["id"] for l in open(path)} if os.path.exists(path) else set()
    todo = [i for i in items if i["id"] not in done]
    with open(path, "a") as f, ThreadPoolExecutor(workers) as ex:
        for n, res in enumerate(ex.map(lambda i: run_one(i, timeout, config_path), todo), 1):
            f.write(json.dumps(res) + "\n")
            f.flush()
            if n % 50 == 0:
                print(f"{n + len(done)}/{len(items)}", flush=True)
    rows = [json.loads(l) for l in open(path)]
    s = summarise(rows)
    json.dump(s, open(os.path.join(out, "summary.json"), "w"), indent=1)
    print(json.dumps(s, indent=1))
    return s
