"""Summary tables for the full Sand3D run (CAD validation + train, AutoMate parts and assemblies).

    python full_report.py   ->  out_full/report.md, out_full/report.json
"""
import json
import os
from collections import Counter

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SETS = [("CAD (validation)", "out_dataset/v030/parts.jsonl"),
        ("CAD (train)", "out_full/cad_train/parts.jsonl"),
        ("AutoMate parts", "out_full/automate_parts/parts.jsonl"),
        ("AutoMate assemblies", "out_full/automate/parts.jsonl")]
ROUTES = ["conventional_as_is", "after_edits", "am_only", "check_units", "no_route", "out_of_scope"]
RNAME = {"conventional_as_is": "makeable as-is", "after_edits": "after edits", "am_only": "3D printing only",
         "check_units": "check units", "no_route": "no route", "out_of_scope": "out of scope"}
PROCS = ["cnc_milling", "sheet_metal", "laser_cutting", "turning", "fdm", "injection_molding", "sand_casting",
         "sla", "wire_edm", "lpbf", "die_casting", "none"]
DETAIL = {"corner_radius": "sharp or deep pocket corner", "drill_size": "non-stock drill size",
          "hole_depth": "deep blind hole", "thread_standard": "non-ISO thread", "blind_pocket": "blind pocket (wire EDM)"}


def _lines(path):
    """A run's parts.jsonl, or its compressed copy in out_full/results/ (what the repository keeps)."""
    full = os.path.join(HERE, path)
    if os.path.exists(full):
        return open(full)
    import gzip
    name = path.split("/")[-2]
    return gzip.open(os.path.join(HERE, "out_full", "results", f"{name}.parts.jsonl.gz"), "rt")


def load(path):
    rows = [json.loads(l) for l in _lines(path)]
    return rows, [p for r in rows for p in r.get("parts", [])]


def stats(rows, parts):
    n = max(len(parts), 1)
    viol = [v for p in parts for vs in p["violations"].values() for v in vs]
    det = Counter()
    for p in parts:
        det.update({v["rule"] for vs in p["violations"].values() for v in vs if v["rule"] in DETAIL})
    errs = Counter((r["error"] or "").split(":")[0] for r in rows if r.get("error"))
    return dict(programs=len(rows), failed=sum(1 for r in rows if r.get("error")), errors=dict(errs.most_common(5)),
                parts=len(parts), unique=len({(round(p["volume"]), tuple(round(x, 1) for x in p["bbox"])) for p in parts}),
                watertight=100 * np.mean([bool(p["watertight"]) for p in parts]) if parts else 0,
                routes={k: 100 * v / n for k, v in Counter(p["route"] for p in parts).items()},
                top={k: 100 * v / n for k, v in Counter(p["top"] or "none" for p in parts).items()},
                traced=100 * sum(1 for v in viol if v["top"]) / max(len(viol), 1), violations=len(viol),
                detail={k: det[k] for k in DETAIL},
                size_med=float(np.median([max(p["bbox"]) for p in parts])) if parts else 0)


def main():
    res = {}
    for name, path in SETS:
        try:
            _lines(path).close()
        except FileNotFoundError:
            continue
        if True:
            res[name] = stats(*load(path))
    names = list(res)
    head = "| | " + " | ".join(names) + " |\n|---|" + "---:|" * len(names)
    row = lambda label, f: f"| {label} | " + " | ".join(f(res[k]) for k in names) + " |"
    out = ["## Full Sand3D run", "", head,
           row("programs", lambda s: f"{s['programs']:,}"),
           row("failed to build", lambda s: f"{s['failed']:,}"),
           row("parts", lambda s: f"{s['parts']:,}"),
           row("closed solids", lambda s: f"{s['watertight']:.1f}%"),
           row("median largest size (mm)", lambda s: f"{s['size_med']:.0f}"),
           row("problems traced to a code line", lambda s: f"{s['traced']:.1f}%"),
           "", "### Verdict (share of parts)", "", head]
    out += [row(RNAME[r], lambda s, r=r: f"{s['routes'].get(r, 0):.1f}%") for r in ROUTES
            if any(res[k]["routes"].get(r) for k in names)]
    out += ["", "### Best process (share of parts)", "", head]
    out += [row(p, lambda s, p=p: f"{s['top'].get(p, 0):.1f}%") for p in PROCS if any(res[k]["top"].get(p) for k in names)]
    out += ["", "### Exact-detail findings (parts)", "", head]
    out += [row(DETAIL[d], lambda s, d=d: f"{s['detail'][d]:,}") for d in DETAIL]
    out += ["", "Build failures by error type: " + "; ".join(f"{k}: {res[k]['errors']}" for k in names)]
    text = "\n".join(out)
    open(os.path.join(HERE, "out_full", "report.md"), "w").write(text + "\n")
    json.dump(res, open(os.path.join(HERE, "out_full", "report.json"), "w"), indent=1)
    print(text)


if __name__ == "__main__":
    main()
