"""ProcessScout: triage a Sand3D program to manufacturing processes, traced to its code.

    python -m processscout.scout program.py entry [--json out.json]
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import time
from collections import Counter

import numpy as np

from . import capability, cost, features, materials, rules
from .measure import measure
from .runner import build, call_parameters, source_line
from .trace import Tracer


def geometry_key(m):
    v = [round(m["volume"], 0), round(m["area"], 0)] + [round(x, 1) for x in m["bbox"]]
    return hashlib.md5(json.dumps(v).encode()).hexdigest()[:10]


def trace_violation(v, part, tracer, b, top=3, area=None):
    """The calls behind a violation, ranked by their share of the flagged surface area.

    Face-list rules (undercut, draft, access...) weight each flagged triangle by its area. Thickness
    rules flag (sample, opposite-hit) pairs from area-weighted samples, so each pair counts once; a
    wall is attributed to the later of the two calls that made its sides."""
    if v.faces is None or len(v.faces) == 0:
        return []
    faces = np.asarray(v.faces)
    tf = lambda f: tracer.face(part.face_tags[f], int(part.face_call[f]))
    if faces.ndim == 2:
        cids = [max(tf(a), tf(c)) if c >= 0 else tf(a) for a, c in faces]
        w = [1.0] * len(cids)
    else:
        cids = [tf(f) for f in faces]
        w = [float(area[f]) if area is not None and f < len(area) else 1.0 for f in faces]
    if not b.calls:
        return trace_faces(faces, part, top)
    share = Counter()
    for cid, wi in zip(cids, w):
        share[cid] += wi
    total = sum(share.values()) or 1.0
    out = []
    for cid, a in sorted(share.items(), key=lambda kv: (-kv[1], kv[0]))[:top]:
        if cid < 0:
            out.append(dict(call=-1, share=round(a / total, 3)))
            continue
        c = b.calls[cid]
        params, literals = call_parameters(b.source, c.line, c.func)
        out.append(dict(call=cid, share=round(a / total, 3), verb=c.verb, line=c.line, func=c.func,
                        code=source_line(b.source, c.line), params=params, literals=literals[:6]))
    return out


def trace_faces(faces, part, top=3):
    """For CAD files: the B-rep faces a violation covers (STEP face index, surface type, radius)."""
    tris = [int(a) for a in (faces.reshape(-1) if faces.ndim == 2 else faces) if int(a) >= 0]
    keys = []
    for t in tris:
        tags = part.face_tags[t]
        fid = next((x.split(":", 1)[1] for x in tags if x.startswith("brep_face:")), None)
        if fid is not None:
            keys.append(fid)
    if not keys:
        return []
    out = []
    for fid, n in Counter(keys).most_common(top):
        tags = next(part.face_tags[t] for t in tris if f"brep_face:{fid}" in part.face_tags[t])
        d = dict(call=-1, share=round(n / len(keys), 3), brep_face=int(fid))
        for x in tags:
            if x.startswith("surface:"):
                d["surface"] = x.split(":", 1)[1]
            elif x.startswith("radius:"):
                d["radius"] = float(x.split(":", 1)[1])
        out.append(d)
    return out


FREEFORM = {"sweep", "wire", "loft", "body", "dent"}
LATHE = {"thread", "knurl"}          # helical, so not axisymmetric, but cut on a lathe


def program_features(part, tracer, b, m):
    """What the program says about the part: the share of its surface made by free-form
    verbs (sweep, loft, wire...), and how much of its bounding stock it leaves (removal)."""
    area = m["_mesh"].area_faces
    cids = np.array([tracer.face(part.face_tags[i], int(part.face_call[i])) for i in range(len(area))])
    verbs = np.array([b.calls[c].verb if c >= 0 else "" for c in cids])
    if not b.calls:
        # CAD file: freeform share from the B-rep surface types (B-spline / other) instead of verbs
        verbs = np.array(["freeform_surface" if "surface:freeform" in t else "" for t in part.face_tags])
    tw = {c.id for c in b.calls.values() if c.verb == "extrude"}
    free = np.isin(verbs, list(FREEFORM) + ["freeform_surface"])
    share = float(area[free].sum() / max(area.sum(), 1e-9))
    bb = np.prod(m["bbox"]) if all(m["bbox"]) else 0
    removal = float(1 - m["volume"] / bb) if bb else 0.0
    lathe = float(area[np.isin(verbs, list(LATHE))].sum() / max(area.sum(), 1e-9))
    return dict(freeform=share if USE_PROGRAM_FEATURES else 0.0, removal=removal,
                lathe=lathe if USE_PROGRAM_FEATURES else 0.0,
                verb_share={v: round(float(area[verbs == v].sum() / max(area.sum(), 1e-9)), 3)
                            for v in set(verbs) if v})


USE_PROGRAM_FEATURES = True
USE_FEATURES = True          # exact-detail checks from the program's numbers (v0.2)


def assess_all(m, fam, grade, th, b, part, tracer, cids, area, req, trace=True):
    """Every process assessed the same way: geometric rules, exact details read from the program,
    and any tolerance or roughness requirement."""
    assess = [rules.assess(m, p, fam, th[p], grade) for p in rules.PROCESSES]
    if trace:
        for a in assess:
            for v in a.violations:
                v.trace = trace_violation(v, part, tracer, b, area=area)
    if USE_FEATURES:
        by_proc = {a.process: a for a in assess}
        for proc, v in features.checks(b, part.name, m, m["_mesh"], cids):
            if v.faces is None and v.trace and v.trace[0].get("call", -1) >= 0:
                v.faces = np.nonzero(cids == v.trace[0]["call"])[0]   # the faces that call made
            if by_proc[proc].applicable:
                by_proc[proc].violations.append(v)
    if req.get("tolerance") is not None or req.get("roughness") is not None:
        for a in assess:
            if a.applicable:
                a.violations.extend(capability.check(a.process, m["bbox"][0], req.get("tolerance"),
                                                     req.get("roughness")))
    return assess


def scout_build(b, thresholds=None, material_override=None, requirements=None, qty=100, viz=None):
    th = thresholds or rules.THRESHOLDS
    tracer = Tracer(b.calls)
    parts = []
    for part in b.parts:
        t0 = time.time()
        m = measure(part)
        m.update(program_features(part, tracer, b, m))
        mat = material_override or part.material
        grade = materials.resolve(mat)
        fam = grade.family if grade else None
        g = grade if (grade and grade.key) else None
        req = requirements or {}
        cids = np.array([tracer.face(part.face_tags[i], int(part.face_call[i])) for i in range(len(part.faces))])
        area = m["_mesh"].area_faces
        assess = assess_all(m, fam, g, th, b, part, tracer, cids, area, req)
        ranked = rules.rank(assess)
        if viz is not None:
            from .html_report import viz_data
            viz[len(parts)] = viz_data(m["_mesh"], assess)
        costs = {}
        for a in ranked:
            g_ = materials.for_cost(grade, a.process)
            est = cost.estimate(a.process, m, g_, qty)
            if est is not None:
                est["priced_as"] = g_.label
                costs[a.process] = est
        caps = {a.process: dict(zip(("tol_typical", "tol_best"), [round(x, 4) for x in capability.achievable(a.process, m["bbox"][0])[0]]),
                                ra=list(capability.achievable(a.process, m["bbox"][0])[1]))
                for a in ranked[:5]}
        by_material = None
        if grade is None:
            # no material declared: the same geometry judged for a few common grades
            by_material = {}
            for rep in materials.representative():
                # the same full pipeline (geometry, exact details, requirements) for each grade
                ra = assess_all(m, rep.family, rep, th, b, part, tracer, cids, area, req, trace=False)
                rr = rules.rank(ra)
                feas = [a.process for a in rr if a.feasible]
                edit = [a.process for a in rr if not a.feasible and a.feasible_after_edits]
                by_material[rep.key] = dict(label=rep.label, route=rules.route(ra, rep.family, m),
                                            top=feas[0] if feas else (edit[0] if edit else None),
                                            feasible=feas, after_edits=edit,
                                            mass_kg=round(m["volume"] * 1e-9 * rep.density, 4))
        parts.append(dict(
            name=part.name, material=mat, family=fam, inferred_material=mat is None,
            grade=grade.key if grade else None, grade_label=grade.label if grade else None,
            mass_kg=round(m["volume"] * 1e-9 * grade.density, 4) if (grade and grade.density) else None,
            by_material=by_material, capability=caps, requirements=req or None, cost=costs,
            geometry=geometry_key(m), route=rules.route(assess, fam, m), verdict=rules.verdict(assess, fam, m),
            measures={k: v for k, v in m.items() if not k.startswith("_")},
            ranking=[dict(process=a.process, feasible=a.feasible, after_edits=a.feasible_after_edits,
                          fit=round(a.fit, 3)) for a in ranked],
            assessments={a.process: dict(applicable=a.applicable, reason=a.reason, fit=round(a.fit, 3),
                                         feasible=a.feasible, after_edits=a.feasible_after_edits,
                                         violations=[dict(rule=v.rule, severity=v.severity, fixable=v.fixable,
                                                          value=v.value, limit=v.limit, message=v.message,
                                                          trace=v.trace) for v in a.violations])
                         for a in assess},
            seconds=round(time.time() - t0, 2)))
    return parts


def scout(program, entry, kwargs=None, thresholds=None, material_override=None, requirements=None, qty=100,
          scale=1.0, split=False, viz=None):
    """`program` is a Sand3D program (.py) or a CAD/mesh file (.step/.stp/.stl/.obj/...)."""
    t0 = time.time()
    from . import geometry_input
    if geometry_input.supported(program):
        b = geometry_input.load(program, split=split, scale=scale)
    else:
        b = build(program, entry, kwargs)
    parts = scout_build(b, thresholds, material_override, requirements, qty, viz) if b.error is None else []
    return dict(program=program, entry=entry, error=b.error, n_parts=len(parts), notes=b.meta or None,
                n_unique=len({p["geometry"] for p in parts}), parts=parts,
                calls=len(b.calls), seconds=round(time.time() - t0, 2))


def _default(o):
    if isinstance(o, (np.integer,)):
        return int(o)
    if isinstance(o, (np.floating,)):
        return float(o)
    if isinstance(o, np.ndarray):
        return o.tolist()
    if isinstance(o, (np.bool_,)):
        return bool(o)
    return str(o)


def dump(report, path):
    with open(path, "w") as f:
        json.dump(report, f, indent=1, default=_default)


def summary(report):
    lines = [f"{report['program']}::{report['entry']}  parts={report['n_parts']} unique={report['n_unique']}"
             f"  {report['seconds']}s" + (f"  ERROR {report['error']}" if report["error"] else "")]
    for p in report["parts"]:
        top = ", ".join(f"{rules.LABEL[r['process']]}{'' if r['feasible'] else '*' if r['after_edits'] else '!'}"
                        for r in p["ranking"][:3])
        lines.append(f"  {p['name']:<24} {p['material'] or '-':<14} {p['route']:<20} {top}")
    return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("program")
    ap.add_argument("entry", nargs="?", default=None)
    ap.add_argument("--json")
    ap.add_argument("--material")
    a = ap.parse_args(argv)
    r = scout(a.program, a.entry, material_override=a.material)
    print(summary(r))
    if a.json:
        dump(r, a.json)


if __name__ == "__main__":
    main(sys.argv[1:])
