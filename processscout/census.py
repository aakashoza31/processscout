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

BODY = r'''
def one(file, th, entry=None):
  r = scout(file, entry or None, thresholds=th)
  out = dict(error=r["error"], seconds=r["seconds"], n_parts=r["n_parts"], n_unique=r["n_unique"], parts=[])
  for p in r["parts"]:
      m = p["measures"]
      feas = [x["process"] for x in p["ranking"] if x["feasible"]]
      edits = [x["process"] for x in p["ranking"] if not x["feasible"] and x["after_edits"]]
      viol = {}
      for proc, a in p["assessments"].items():
          if a["applicable"]:
              viol[proc] = [dict(rule=v["rule"], severity=v["severity"], fixable=v["fixable"],
                                 top=((v["trace"][0].get("verb"), v["trace"][0].get("line"))
                                      if v["trace"] and v["trace"][0].get("line") is not None else None),
                                 params=sorted((v["trace"][0].get("params") or {}).keys()) if v["trace"] else [])
                            for v in a["violations"]]
      out["parts"].append(dict(name=p["name"], material=p["material"], route=p["route"], feasible=feas,
                               makeable_now_any=p["verdict"]["makeable_now_any"],
                               makeable_now_conventional=p["verdict"]["makeable_now_conventional"],
                               after_edits=edits, top=feas[0] if feas else (edits[0] if edits else None),
                               watertight=m["watertight"], bbox=m["bbox"], volume=m["volume"], t_min=m["t_min"],
                               t_med=m["t_med"], axisym=m["axisym"], prism=m["prism"], undercut=m["undercut"],
                               inaccessible=m["inaccessible"], n_tris=m["n_tris"], violations=viol))
  return out
'''

HEAD = r'''
import sys, json
sys.path.insert(0, sys.argv[1])
from processscout import config
from processscout.scout import scout
th = config.apply(config.load(sys.argv[3] or None))
'''

CHILD = HEAD + BODY + r'''
print("@@RESULT " + json.dumps(one(sys.argv[2], th, sys.argv[4] if len(sys.argv) > 4 else None), default=str))
'''

# many programs per process (saves start-up time); a per-program alarm stops a hang
BATCH_CHILD = HEAD + BODY + r'''
import signal
def _alarm(*a):
  raise TimeoutError
signal.signal(signal.SIGALRM, _alarm)
items = json.loads(sys.stdin.read())
tmo = int(sys.argv[2])
for it in items:
  signal.alarm(tmo)
  try:
    out = one(it["file"], th, it.get("entry"))
  except TimeoutError:
    out = dict(error=f"timeout {tmo}s", parts=[])
  except Exception as e:
    out = dict(error=f"{type(e).__name__}: {e}"[:300], parts=[])
  signal.alarm(0)
  out["id"] = it["id"]
  print("@@RESULT " + json.dumps(out, default=str), flush=True)
'''


def run_one(item, timeout, config_path):
    try:
        cp = subprocess.run([sys.executable, "-I", "-c", CHILD, PKG_PARENT, item["file"], config_path or "", item.get("entry") or ""],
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


def run_batch(items, timeout, config_path):
    """Run several programs in one process. If the process dies (e.g. out of memory), the program
    it died on is recorded as a crash and the rest are run again."""
    if not items:
        return []
    try:
        cp = subprocess.run([sys.executable, "-I", "-c", BATCH_CHILD, PKG_PARENT, str(timeout), config_path or ""],
                            input=json.dumps(items), capture_output=True, text=True,
                            timeout=timeout * len(items) + 60, cwd="/tmp" if os.path.isdir("/tmp") else None)
        out, err = cp.stdout, cp.stderr
    except subprocess.TimeoutExpired as e:
        out = e.stdout.decode() if isinstance(e.stdout, bytes) else (e.stdout or "")
        err = "batch timeout"
    res = {}
    for line in out.splitlines():
        if line.startswith("@@RESULT "):
            r = json.loads(line[len("@@RESULT "):])
            res[r["id"]] = r
    got = [res[i["id"]] for i in items if i["id"] in res]
    missing = [i for i in items if i["id"] not in res]
    if missing:
        first = missing[0]
        got.append(dict(id=first["id"], parts=[],
                        error="crash: " + ((err or "").strip().splitlines() or ["?"])[-1][:300]))
        got += run_batch(missing[1:], timeout, config_path)
    return got


def summarise(rows):
    parts = [p for r in rows for p in r["parts"]]
    viol = [v for p in parts for vs in p["violations"].values() for v in vs]
    hard = Counter((proc, v["rule"]) for p in parts for proc, vs in p["violations"].items()
                   for v in vs if v["severity"] == "hard" and proc == p["top"])
    return dict(programs=len(rows), failed=sum(bool(r.get("error")) for r in rows), parts=len(parts),
                routes=dict(Counter(p["route"] for p in parts)),
                top_process=dict(Counter(p["top"] or "none" for p in parts).most_common()),
                blocking_on_top_process=[dict(process=k[0], rule=k[1], parts=n) for k, n in hard.most_common(10)],
                violations=len(viol), traced=sum(bool(v["top"]) and v["top"][1] is not None for v in viol))


def run(items, out, workers=2, timeout=90, config_path=None, batch=1):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "parts.jsonl")
    done = {json.loads(l)["id"] for l in open(path)} if os.path.exists(path) else set()
    todo = [i for i in items if i["id"] not in done]
    if batch > 1:
        groups = [todo[k:k + batch] for k in range(0, len(todo), batch)]
        work = lambda g: run_batch(g, timeout, config_path)
    else:
        groups = [[i] for i in todo]
        work = lambda g: [run_one(g[0], timeout, config_path)]
    n = 0
    with open(path, "a") as f, ThreadPoolExecutor(workers) as ex:
        for results in ex.map(work, groups):
            for res in results:
                f.write(json.dumps(res) + "\n")
                n += 1
            f.flush()
            print(f"{n + len(done)}/{len(items)}", flush=True)
    rows = [json.loads(l) for l in open(path)]
    s = summarise(rows)
    json.dump(s, open(os.path.join(out, "summary.json"), "w"), indent=1)
    print(json.dumps(s, indent=1))
    return s
