"""Ablations: tracing source (tags / geometry / hybrid), program features, edge exclusion."""
import importlib
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "validation"))
import numpy as np  # noqa: E402

from processscout import measure as M, scout as S, trace as T  # noqa: E402

SUITES = ["suite", "heldout", "heldout2"]


def defect_lines(path):
    out, func = {}, None
    for i, line in enumerate(open(path).read().splitlines(), 1):
        m = re.match(r"def (\w+)\(", line)
        if m:
            func = m.group(1)
        m = re.search(r"# DEFECT: \w+(?: for=(\w+))?", line)
        if m:
            out[m.group(1) or func] = i
    return out


def tracing_ablation():
    res = {}
    orig_face = T.Tracer.face

    def geo_only(self, tags, geo):
        return geo if geo is not None else -1

    def tags_only(self, tags, geo):
        return orig_face(self, tags, -1)

    for mode, fn in [("hybrid", orig_face), ("tags_only", tags_only), ("geometry_only", geo_only)]:
        T.Tracer.face = fn
        hits = tot = 0
        for sname in SUITES:
            mod = importlib.import_module(sname)
            path = os.path.join(ROOT, "validation", sname + ".py")
            lines = defect_lines(path)
            for name, (proc, rule, _) in mod.DEFECTS.items():
                r = S.scout(path, name)
                want = getattr(mod, "DEFECT_PART", {}).get(name)
                part = next((q for q in r["parts"] if want and q["name"] == want), r["parts"][0])
                v = [x for x in part["assessments"][proc]["violations"] if x["rule"] == rule]
                tot += 1
                if v and v[0]["trace"] and v[0]["trace"][0].get("line") == lines[name]:
                    hits += 1
        res[mode] = dict(line_at_1=hits, n=tot)    # all suites together; per suite in tracing_by_suite
    T.Tracer.face = orig_face
    return res


def ranking(program_features=True, detail_checks=True):
    """program_features: fit features read from the code (lathe, free-form share).
    detail_checks: exact-detail checks read from the code (drills, threads, corners).
    Both off = geometry only, as for a plain mesh."""
    S.USE_PROGRAM_FEATURES = program_features
    S.USE_FEATURES = detail_checks
    out = {}
    for sname in SUITES:
        mod = importlib.import_module(sname)
        path = os.path.join(ROOT, "validation", sname + ".py")
        hit = 0
        misses = []
        for name, (label, accept) in mod.ACCEPT.items():
            r = S.scout(path, name)
            p = r["parts"][0]
            feas = [x["process"] for x in p["ranking"] if x["feasible"]]
            top = feas[0] if feas else (p["ranking"][0]["process"] if p["ranking"] else None)
            if top in accept:
                hit += 1
            else:
                misses.append((name, top))
        out[sname] = dict(top1=hit, n=len(mod.ACCEPT), misses=misses)
    S.USE_PROGRAM_FEATURES = True
    S.USE_FEATURES = True
    return out


def edge_exclusion():
    """Spurious min-wall flags on the clean (non-defect) parts, with and without edge exclusion."""
    orig = M._sharp_edge_distance
    res = {}
    for mode in ("with_exclusion", "without_exclusion"):
        if mode == "without_exclusion":
            M._sharp_edge_distance = lambda mesh, pts, angle=30.0: np.full(len(pts), np.inf)
        flagged = tot = 0
        tmins = {}
        for sname in SUITES:
            mod = importlib.import_module(sname)
            path = os.path.join(ROOT, "validation", sname + ".py")
            for name in mod.ACCEPT:
                r = S.scout(path, name)
                p = r["parts"][0]
                tot += 1
                tmins[name] = p["measures"]["t_min"]
                proc = mod.ACCEPT[name][0]
                if any(v["rule"] == "min_wall" for v in p["assessments"][proc]["violations"]):
                    flagged += 1
        res[mode] = dict(spurious_min_wall_on_intended_process=flagged, n=tot, t_min=tmins)
        M._sharp_edge_distance = orig
    return res


if __name__ == "__main__":
    out = dict(tracing=tracing_ablation(), ranking_full=ranking(True, True),
               ranking_without_program_fit_features=ranking(False, True),
               ranking_geometry_only=ranking(False, False), edge=edge_exclusion())
    json.dump(out, open(os.path.join(ROOT, "experiments", "ablations.json"), "w"), indent=1, default=str)
    print(json.dumps({k: (v if k != "edge" else {m: {kk: vv for kk, vv in d.items() if kk != "t_min"}
                                                 for m, d in v.items()}) for k, v in out.items()}, indent=1))
