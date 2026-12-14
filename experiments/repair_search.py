"""Parameter-only repair: can changing one entry-function parameter remove a seeded defect,
and how many rebuilds does the search take with and without the traced parameter first?

For each defect: the target is the seeded rule gone for the intended process with no hard
violation left (the process feasible). Candidates: each numeric parameter of the entry
function at x0.25 ... x4 of its default (0 for a default of 0 is skipped). Search order
`traced`: the parameters ProcessScout traced the violation to, then the rest; `blind`: the
expected cost over every ordering of the parameters (the mean rank of the first fixing one).
"""
import importlib
import inspect
import itertools
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "validation"))
from processscout.scout import scout  # noqa: E402

FACTORS = [0.25, 0.5, 0.75, 1.25, 1.5, 2.0, 3.0, 4.0]


def fixed(path, name, kwargs, proc, rule):
    r = scout(path, name, kwargs)
    if r["error"] or not r["parts"]:
        return False, r["error"]
    a = r["parts"][0]["assessments"][proc]
    gone = not any(v["rule"] == rule for v in a["violations"])
    return gone and a["feasible"], None


def run():
    rows = []
    for sname in ("suite", "heldout"):
        mod = importlib.import_module(sname)
        path = os.path.join(ROOT, "validation", sname + ".py")
        for name, (proc, rule, _) in mod.DEFECTS.items():
            fn = getattr(mod, name)
            params = {k: p.default for k, p in inspect.signature(fn).parameters.items()
                      if isinstance(p.default, (int, float)) and not isinstance(p.default, bool) and p.default != 0}
            base = scout(path, name)
            v = [x for x in base["parts"][0]["assessments"][proc]["violations"] if x["rule"] == rule]
            traced = []
            for t in (v[0]["trace"] if v else []):
                for k in (t.get("params") or {}):
                    if k in params and k not in traced:
                        traced.append(k)
            # which parameters can fix it, and at which value (first factor that works)
            fixes, cost_of = {}, {}
            for k, d in params.items():
                n = 0
                for f in FACTORS:
                    n += 1
                    ok, err = fixed(path, name, {k: d * f}, proc, rule)
                    if ok:
                        fixes[k] = d * f
                        break
                cost_of[k] = n                     # rebuilds spent on k (all of them if no fix)
            order = traced + [k for k in params if k not in traced]

            def cost(order):
                c = 0
                for k in order:
                    if k in fixes:
                        return c + cost_of[k]
                    c += cost_of[k]
                return None                         # no single parameter fixes it

            traced_cost = cost(order)
            perms = list(itertools.permutations(params)) if len(params) <= 7 else None
            blind = [cost(list(p)) for p in perms] if perms else []
            blind_ok = [b for b in blind if b is not None]
            rows.append(dict(suite=sname, defect=name, process=proc, rule=rule, params=list(params),
                             traced_params=traced, fixing_params=fixes,
                             traced_cost=traced_cost,
                             blind_cost=(sum(blind_ok) / len(blind_ok)) if blind_ok else None,
                             total_rebuilds=sum(cost_of.values())))
            print(rows[-1])
    json.dump(rows, open(os.path.join(ROOT, "experiments", "repair_search.json"), "w"), indent=1)


if __name__ == "__main__":
    run()
