"""One-parameter violation removal, with a size guard (v2, after an AI-assisted technical audit).

For each planted defect: change one numeric parameter of the entry function by a factor in
FACTORS and rebuild. A change counts as a fix only when
  1. the planted rule is gone for the intended process and that process has no hard violation, and
  2. the part keeps its size: every bounding-box dimension within +/-GUARD_BOX of the original and
     the volume between GUARD_VOL[0] and GUARD_VOL[1] times the original (so "fixes" that shrink
     the whole part or fill it in are rejected, while thickening a thin wall, which can double a
     shell's volume, is allowed). The guard limits are a judgement, not a standard.
This is rule-violation removal, not engineering repair: no check of function or strength is made.

Reported per defect: whether any guarded fix exists, which parameters give one, whether one of
them is the planted parameter (an on-target fix), the rank of the planted parameter in the traced
list, and rebuilds to the first fix when the traced parameters are tried first vs the expected
cost over all orders ("blind"). Development, held-out and held-out-2 defects are reported separately.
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

FACTORS = [0.5, 0.75, 1.25, 1.5, 2.0]
GUARD_BOX = 0.10
GUARD_VOL = (0.5, 2.0)


def pick(r, want):
    return next((q for q in r["parts"] if want and q["name"] == want), r["parts"][0])


def shape(r, want=None):
    p = pick(r, want)["measures"]
    return p["bbox"], p["volume"]


def check(path, name, kwargs, proc, rule, ref, want=None):
    r = scout(path, name, kwargs)
    if r["error"] or not r["parts"]:
        return dict(ok=False, why="build error")
    a = pick(r, want)["assessments"][proc]
    gone = not any(v["rule"] == rule for v in a["violations"])
    if not (gone and a["feasible"]):
        return dict(ok=False, why="still violated")
    (b0, v0), (b1, v1) = ref, shape(r, want)
    box_ok = all(abs(x1 - x0) <= GUARD_BOX * x0 for x0, x1 in zip(b0, b1))
    vol_ok = GUARD_VOL[0] * v0 <= v1 <= GUARD_VOL[1] * v0
    if not (box_ok and vol_ok):
        return dict(ok=False, why="size changed", unguarded=True)
    return dict(ok=True)


def run():
    rows = []
    names = {"suite": "development", "heldout": "held-out", "heldout2": "held-out 2"}
    for sname in names:
        mod = importlib.import_module(sname)
        path = os.path.join(ROOT, "validation", sname + ".py")
        for name, (proc, rule, planted) in mod.DEFECTS.items():
            fn = getattr(mod, name)
            params = {k: p.default for k, p in inspect.signature(fn).parameters.items()
                      if isinstance(p.default, (int, float)) and not isinstance(p.default, bool) and p.default != 0}
            want = getattr(mod, "DEFECT_PART", {}).get(name)
            base = scout(path, name)
            ref = shape(base, want)
            v = [x for x in pick(base, want)["assessments"][proc]["violations"] if x["rule"] == rule]
            if not v:   # the planted defect is not detected: there is nothing to remove
                rows.append(dict(suite=names[sname], defect=name, process=proc, rule=rule, detected=False,
                                 planted_param=planted if planted in params else None, params=list(params),
                                 traced_params=[], planted_rank_in_trace=None, guarded_fixes={},
                                 rejected_by_size_guard={}, on_target_fix=False, traced_cost=None, blind_cost=None))
                print(rows[-1], flush=True)
                continue
            traced = []
            for t in (v[0]["trace"] if v else []):
                for k in (t.get("params") or {}):
                    if k in params and k not in traced:
                        traced.append(k)
            fixes, unguarded, cost_of = {}, {}, {}
            for k, d in params.items():
                n = 0
                for f in FACTORS:
                    n += 1
                    res = check(path, name, {k: d * f}, proc, rule, ref, want)
                    if res["ok"]:
                        fixes[k] = round(d * f, 4)
                        break
                    if res.get("unguarded") and k not in unguarded:
                        unguarded[k] = round(d * f, 4)
                cost_of[k] = n
            order = traced + [k for k in params if k not in traced]

            def cost(o):
                c = 0
                for k in o:
                    if k in fixes:
                        return c + cost_of[k]
                    c += cost_of[k]
                return None

            perms = list(itertools.permutations(params)) if len(params) <= 7 else []
            blind = [b for b in (cost(list(p)) for p in perms) if b is not None]
            rows.append(dict(
                suite=names[sname], defect=name, process=proc, rule=rule, detected=True,
                planted_param=planted if planted in params else None, params=list(params), traced_params=traced,
                planted_rank_in_trace=(traced.index(planted) + 1) if planted in traced else None,
                guarded_fixes=fixes, rejected_by_size_guard=unguarded,
                on_target_fix=bool(planted and planted in fixes),
                traced_cost=cost(order), blind_cost=(sum(blind) / len(blind)) if blind else None))
            print(rows[-1], flush=True)
    json.dump(dict(factors=FACTORS, guard_box=GUARD_BOX, guard_vol=GUARD_VOL, rows=rows),
              open(os.path.join(ROOT, "experiments", "repair_search_v2.json"), "w"), indent=1)


def summary(path=os.path.join(ROOT, "experiments", "repair_search_v2.json")):
    d = json.load(open(path))
    out = {}
    for s in ("development", "held-out", "held-out 2", "all"):
        rr = [r for r in d["rows"] if s == "all" or r["suite"] == s]
        fx = [r for r in rr if r["traced_cost"] is not None]
        el = [r for r in rr if r["planted_param"]]
        out[s] = dict(
            defects=len(rr), guarded_fix_exists=len(fx), on_target=sum(r["on_target_fix"] for r in rr),
            traced_mean=round(sum(r["traced_cost"] for r in fx) / len(fx), 2) if fx else None,
            blind_mean=round(sum(r["blind_cost"] for r in fx) / len(fx), 2) if fx else None,
            traced_worse=[r["defect"] for r in fx if r["traced_cost"] > r["blind_cost"]],
            planted_param_first=sum(r["planted_rank_in_trace"] == 1 for r in el), planted_param_eligible=len(el),
            planted_param_listed=sum(r["planted_rank_in_trace"] is not None for r in el))
    return out


if __name__ == "__main__":
    if "--summary" not in sys.argv:
        run()
    print(json.dumps(summary(), indent=1))
