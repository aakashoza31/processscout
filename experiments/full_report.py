"""Summary tables for the dataset runs, all with ProcessScout v0.7.0 (one code version).

Sets: Sand3D CAD (validation and train splits), Sand3D AutoMate (single parts and assemblies)
and a random 300-mesh ABC sample.

    python full_report.py   ->  out_v07/report.md, out_v07/report.json

Definitions used everywhere in the paper:
  * a part has an exact-detail finding of a kind if any process reports that rule for it;
  * a violation is "traced to a line" if its top-ranked source call has a line number;
  * "mold-locking undercut" = undercut area share > 1 %, "unreachable faces" = > 2 % of area
    not reachable along any of the six axis directions (the default rule limits).
"""
import gzip
import json
import os
from collections import Counter

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
RUN = os.path.join(HERE, "out_v07")
SETS = [("CAD (validation)", "cad_val"), ("CAD (train)", "cad_train"),
        ("AutoMate parts", "automate_parts"), ("AutoMate assemblies", "automate"), ("ABC sample", "abc300")]
GROUPS = {"Sand3D CAD": ["cad_val", "cad_train"], "Sand3D AutoMate": ["automate_parts", "automate"],
          "ABC sample": ["abc300"]}
ROUTES = ["conventional_as_is", "am_now", "after_edits", "am_only", "check_units", "no_route", "out_of_scope"]
RNAME = {"conventional_as_is": "makeable as-is (conventional)", "am_now": "printable now, conventional after edits",
         "after_edits": "after edits", "am_only": "3D printing only", "check_units": "check units",
         "no_route": "no route", "out_of_scope": "out of scope"}
PROCS = ["cnc_milling", "sheet_metal", "laser_cutting", "turning", "fdm", "injection_molding", "sand_casting",
         "sla", "wire_edm", "lpbf", "die_casting", "none"]
DETAIL = {"corner_radius": "sharp or deep pocket corner", "drill_size": "non-stock drill size",
          "hole_depth": "deep blind hole", "thread_standard": "non-ISO thread", "blind_pocket": "blind pocket (wire EDM)"}


def lines(name):
    """A run's parts.jsonl, or its compressed copy in out_v07/results/ (what the repository keeps)."""
    full = os.path.join(RUN, name, "parts.jsonl")
    if os.path.exists(full):
        return open(full)
    return gzip.open(os.path.join(RUN, "results", f"{name}.parts.jsonl.gz"), "rt")


def load(name):
    rows = [json.loads(l) for l in lines(name)]
    return rows, [p for r in rows for p in r.get("parts", [])]


def stats(rows, parts):
    n = max(len(parts), 1)
    viol = [v for p in parts for vs in p["violations"].values() for v in vs]
    det = Counter()
    for p in parts:
        det.update({v["rule"] for vs in p["violations"].values() for v in vs if v["rule"] in DETAIL})
    errs = Counter((r["error"] or "").split(":")[0] for r in rows if r.get("error"))
    pct = lambda k: 100 * k / n
    return dict(programs=len(rows), failed=sum(1 for r in rows if r.get("error")), errors=dict(errs.most_common(5)),
                parts=len(parts),
                watertight=pct(sum(bool(p["watertight"]) for p in parts)),
                routes={k: pct(v) for k, v in Counter(p["route"] for p in parts).items()},
                route_counts=dict(Counter(p["route"] for p in parts)),
                makeable_now_any=pct(sum(bool(p.get("makeable_now_any")) for p in parts)),
                makeable_now_conventional=pct(sum(bool(p.get("makeable_now_conventional")) for p in parts)),
                top={k: pct(v) for k, v in Counter(p["top"] or "none" for p in parts).items()},
                violations=len(viol), traced_n=sum(1 for v in viol if v.get("top")),
                traced=100 * sum(1 for v in viol if v.get("top")) / max(len(viol), 1),
                detail={k: det[k] for k in DETAIL},
                undercut=pct(sum((p.get("undercut") or 0) > 0.01 for p in parts)),
                unreachable=pct(sum((p.get("inaccessible") or 0) > 0.02 for p in parts)),
                min_wall_any=pct(sum(any(v["rule"] == "min_wall" for vs in p["violations"].values() for v in vs)
                                     for p in parts)),
                enclosed_void=sum(any(v["rule"] == "enclosed_void" for vs in p["violations"].values() for v in vs)
                                  for p in parts),
                size_med=float(np.median([max(p["bbox"]) for p in parts])) if parts else 0,
                seconds_mean=float(np.mean([r["seconds"] for r in rows if r.get("seconds")])) if rows else 0)


def available():
    out = []
    for label, name in SETS:
        try:
            lines(name).close()
            out.append((label, name))
        except FileNotFoundError:
            pass
    return out


def main():
    res, cache = {}, {}
    for label, name in available():
        cache[name] = load(name)
        res[label] = stats(*cache[name])
    for g, names in GROUPS.items():
        if all(n in cache for n in names):
            res[g] = stats(sum((cache[n][0] for n in names), []), sum((cache[n][1] for n in names), []))
    names = list(res)
    head = "| | " + " | ".join(names) + " |\n|---|" + "---:|" * len(names)
    row = lambda label, f: f"| {label} | " + " | ".join(f(res[k]) for k in names) + " |"
    out = ["## Dataset runs, ProcessScout v0.7.0", "", head,
           row("programs / files", lambda s: f"{s['programs']:,}"),
           row("failed to build or load", lambda s: f"{s['failed']:,}"),
           row("parts", lambda s: f"{s['parts']:,}"),
           row("closed solids", lambda s: f"{s['watertight']:.1f}%"),
           row("median largest size (mm)", lambda s: f"{s['size_med']:.0f}"),
           row("makeable now by some process", lambda s: f"{s['makeable_now_any']:.1f}%"),
           row("makeable now by a conventional process", lambda s: f"{s['makeable_now_conventional']:.1f}%"),
           row("mold-locking undercut (>1% of area)", lambda s: f"{s['undercut']:.1f}%"),
           row("unreachable faces (>2% of area)", lambda s: f"{s['unreachable']:.1f}%"),
           row("min-wall finding on some process", lambda s: f"{s['min_wall_any']:.1f}%"),
           row("violations traced to a code line", lambda s: f"{s['traced']:.1f}%"),
           "", "### Verdict (share of parts)", "", head]
    out += [row(RNAME[r], lambda s, r=r: f"{s['routes'].get(r, 0):.1f}%") for r in ROUTES
            if any(res[k]["routes"].get(r) for k in names)]
    out += ["", "### Best process (share of parts)", "", head]
    out += [row(p, lambda s, p=p: f"{s['top'].get(p, 0):.1f}%") for p in PROCS if any(res[k]["top"].get(p) for k in names)]
    out += ["", "### Exact-detail findings (parts with the finding on any process)", "", head]
    out += [row(DETAIL[d], lambda s, d=d: f"{s['detail'][d]:,}") for d in DETAIL]
    out += ["", "Build failures by error type: " + "; ".join(f"{k}: {res[k]['errors']}" for k in names)]
    text = "\n".join(out)
    open(os.path.join(RUN, "report.md"), "w").write(text + "\n")
    json.dump(res, open(os.path.join(RUN, "report.json"), "w"), indent=1)
    print(text)


if __name__ == "__main__":
    main()
