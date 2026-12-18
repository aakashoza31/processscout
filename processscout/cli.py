"""processscout command line.

    processscout check PROGRAM [ENTRY] [--material M] [--config rules.yaml] [--json out.json]
    processscout census FOLDER_OR_PARQUET --out DIR [--workers N] [--config rules.yaml]
    processscout rules [--out my_rules.yaml]
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import sys

from . import __version__, config, geometry_input, rules
from .scout import dump, scout

ROUTE = {"conventional_as_is": "makeable as-is (conventional process)",
         "am_now": "printable now; conventional processes need design edits",
         "after_edits": "makeable after design edits",
         "am_only": "3D printing only",
         "no_route": "no manufacturing route found",
         "check_units": "check units (size looks like inches read as mm)",
         "out_of_scope": "material out of scope"}


def _label(p):
    return rules.LABEL.get(p, p)


def report_text(r: dict, top: int = 3) -> str:
    out = [f"ProcessScout {__version__}   {r['program']}" + (f"::{r['entry']}" if r["entry"] else "")]
    if r["error"]:
        out.append(f"  program failed to build: {r['error']}")
        return "\n".join(out)
    out.append(f"  {r['n_parts']} part(s), {r['n_unique']} unique, {r['seconds']} s")
    for n in (r.get("notes") or {}).get("simplified", []):
        out.append(f"  note: large mesh simplified from {n['from_tris']:,} to {n['to_tris']:,} triangles before measuring;"
                   " the thinnest walls may be slightly off")
    for p in r["parts"]:
        mat = p.get("grade_label") or p["material"] or "not declared (all material families allowed)"
        out.append("")
        out.append(f"Part {p['name']}   material: {mat}")
        b = p["measures"]["bbox"]
        mass = f"   mass {p['mass_kg'] * 1000:.0f} g" if p.get("mass_kg") else ""
        out.append(f"  size {b[0]:.1f} x {b[1]:.1f} x {b[2]:.1f} mm{mass}   verdict: {ROUTE.get(p['route'], p['route'])}")
        vd = p.get("verdict") or {}
        if vd:
            now = ", ".join(_label(x) for x in vd["processes_now"]) or "none"
            later = ", ".join(_label(x) for x in vd["processes_after_edits"]) or "none"
            out.append(f"  makeable now by: {now}   after edits: {later}")
            out.append("  (makeable = no blocking problem found under the implemented rules; not a production sign-off)")
        if p.get("by_material"):
            out.append("  If made in:")
            for k, x in p["by_material"].items():
                out.append(f"    {x['label']:<22} {_label(x['top']) if x['top'] else 'no route':<18} "
                           f"{ROUTE.get(x['route'], x['route']).split(' (')[0]}  ({x['mass_kg'] * 1000:.0f} g)")
        out.append("  Processes:")
        for i, x in enumerate(p["ranking"][:top], 1):
            state = "feasible" if x["feasible"] else ("after edits" if x["after_edits"] else "not feasible")
            cap = (p.get("capability") or {}).get(x["process"])
            capt = (f"   holds ±{cap['tol_typical']:.3g} mm (best ±{cap['tol_best']:.3g}), Ra {cap['ra'][0]:g}–{cap['ra'][1]:g} µm"
                    if cap else "")
            out.append(f"    {i}. {_label(x['process']):<18} {state:<13} fit {x['fit']:.2f}{capt}")
            est = (p.get("cost") or {}).get(x["process"])
            if est:
                out.append(f"       ~${est['unit']:,.2f}/part at {est['qty']} (one-time ${est['fixed']:,.0f}, then "
                           f"${est['per_part']:,.2f}/part; priced as {est['priced_as']}; {'; '.join(est['notes'])})")
        shown = [x["process"] for x in p["ranking"][:top]]
        lead = next((x["process"] for x in p["ranking"] if x["feasible"]), None)
        costs = p.get("cost") or {}
        if lead in costs:
            from .cost import crossover
            for alt, est in costs.items():
                q = crossover(costs[lead], est)
                ok = p["assessments"][alt]["feasible"] or p["assessments"][alt]["after_edits"]
                if q and ok and 1 < q < 1_000_000:
                    edit = "" if p["assessments"][alt]["feasible"] else " (after design edits)"
                    out.append(f"  Volume: {_label(alt)}{edit} becomes cheaper than {_label(lead)} above about {q:,} parts")
        edits = [x["process"] for x in p["ranking"] if not x["feasible"] and x["after_edits"]
                 and x["process"] not in shown][:top]
        if edits:
            out.append("  Also possible after edits: " + ", ".join(_label(e) for e in edits))
        for proc in shown + edits:
            for v in p["assessments"][proc]["violations"]:
                out.append(f"  [{_label(proc)}] {v['severity']}: {v['message']}")
                for t in v["trace"][:2]:
                    if "brep_face" in t:
                        surf = t.get("surface", "surface") + (f" r={t['radius']:g} mm" if "radius" in t else "")
                        out.append(f"      -> CAD face #{t['brep_face']} ({surf}, {100 * t['share']:.0f}% of flagged area)")
                        continue
                    if t.get("call", -1) < 0:
                        continue
                    params = ", ".join(f"{k}={val}" for k, val in (t.get("params") or {}).items())
                    out.append(f"      -> line {t['line']} ({t['verb']}, {100 * t['share']:.0f}% of flagged area): "
                               f"{t['code'][:90]}")
                    if params:
                        out.append(f"         parameters: {params[:110]}")
    return "\n".join(out)


UNITS = {"mm": 1.0, "cm": 10.0, "m": 1000.0, "in": 25.4}


def cmd_check(a):
    th = config.apply(config.load(a.config))
    req = {k: v for k, v in (("tolerance", a.tolerance), ("roughness", a.roughness)) if v is not None}
    viz = {} if a.html else None
    r = scout(a.program, a.entry, thresholds=th, material_override=a.material, requirements=req or None, qty=a.qty,
              scale=UNITS[a.units], split=a.split, viz=viz)
    print(report_text(r, a.top))
    if a.html:
        from .html_report import render
        with open(a.html, "w", encoding="utf-8") as fh:
            fh.write(render(r, viz, a.top))
        print(f"\nHTML report: {a.html}")
    if a.json:
        dump(r, a.json)
    return 1 if r["error"] else 0


def _programs(src, tmp):
    """(id, file) for every program in a folder of .py files or a Sand3D parquet file."""
    if os.path.isdir(src):
        for root, dirs, files in os.walk(src):   # sub-folders too (e.g. ABC: one folder per part)
            dirs.sort()
            for f in sorted(files):
                if f.endswith(".py") or geometry_input.supported(f):
                    yield os.path.splitext(f)[0], os.path.abspath(os.path.join(root, f)), None
        return
    import pyarrow.parquet as pq
    cols = pq.read_schema(src).names
    t = pq.read_table(src, columns=["id", "program"] + (["entry"] if "entry" in cols else [])).to_pandas()
    tmp = os.path.abspath(tmp)            # the census runs each program from another directory
    os.makedirs(tmp, exist_ok=True)
    for row in t.itertuples():
        safe = "".join(c if c.isalnum() or c in "-_" else "_" for c in row.id)
        path = os.path.join(tmp, safe + ".py")
        with open(path, "w") as fh:
            fh.write(row.program)
        entry = getattr(row, "entry", None)
        yield row.id, path, (entry if isinstance(entry, str) and entry.strip() else None)   # empty or NaN: module-level


def cmd_census(a):
    from .census import run
    os.makedirs(a.out, exist_ok=True)
    items = [dict(id=i, file=f, entry=e) for i, f, e in _programs(a.source, os.path.join(a.out, "_programs"))]
    if a.limit:
        items = items[:a.limit]
    run(items, a.out, workers=a.workers, timeout=a.timeout, config_path=a.config, batch=a.batch)
    return 0


def cmd_materials(a):
    from . import materials
    for k, m in materials.library().items():
        print(f"{k:<18} {m.label:<32} {m.family:<10} {m.density:>6.0f} kg/m3   {', '.join(_label(p) for p in sorted(m.processes))}")
    return 0


def cmd_rules(a):
    if a.out:
        shutil.copy(config.DEFAULT, a.out)
        print(f"wrote {a.out}")
    else:
        sys.stdout.write(open(config.DEFAULT).read())
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(prog="processscout", description="Manufacturability screening for Sand3D CAD programs.")
    ap.add_argument("--version", action="version", version=__version__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check", help="check one program")
    c.add_argument("program", help="a Sand3D program (.py) or a CAD/mesh file (.step .stp .stl .obj .ply .glb)")
    c.add_argument("entry", nargs="?", default=None, help="function to call (omit for module-level programs)")
    c.add_argument("--material", help="material for every part: a grade (see `processscout materials`), a Sand3D preset or a family")
    c.add_argument("--config", help="YAML rule file overriding the defaults")
    c.add_argument("--tolerance", type=float, help="required general tolerance, +/- mm")
    c.add_argument("--roughness", type=float, help="required surface roughness Ra, micrometres")
    c.add_argument("--qty", type=int, default=100, help="batch size for cost estimates (default 100)")
    c.add_argument("--json", help="write the full report as JSON")
    c.add_argument("--html", help="write a report with a 3D view of each problem (one self-contained .html file)")
    c.add_argument("--units", choices=sorted(UNITS), default="mm",
                   help="units of a CAD/mesh file (STEP files are read in mm; default mm)")
    c.add_argument("--split", action="store_true", help="treat each separate body in a mesh as its own part")
    c.add_argument("--top", type=int, default=3, help="processes to show per part")
    c.set_defaults(fn=cmd_check)
    s = sub.add_parser("census", help="check every program in a folder or a Sand3D parquet file")
    s.add_argument("source")
    s.add_argument("--out", required=True)
    s.add_argument("--workers", type=int, default=2)
    s.add_argument("--timeout", type=int, default=90)
    s.add_argument("--limit", type=int, default=0)
    s.add_argument("--batch", type=int, default=1,
                   help="programs per worker process (e.g. 25: faster start-up; a crash only re-runs the rest)")
    s.add_argument("--config")
    s.set_defaults(fn=cmd_census)
    mt = sub.add_parser("materials", help="list the material grades")
    mt.set_defaults(fn=cmd_materials)
    r = sub.add_parser("rules", help="print or copy the default rule file")
    r.add_argument("--out")
    r.set_defaults(fn=cmd_rules)
    a = ap.parse_args(argv)
    return a.fn(a)


if __name__ == "__main__":
    sys.exit(main())
