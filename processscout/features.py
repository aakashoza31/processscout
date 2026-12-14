"""Exact-detail checks read from the program's own numbers, not from the mesh: hole sizes and
depths, thread sizes, and the inside-corner radius of pockets against the cutter it implies.

Each finding is a rule Violation for one process, already traced to the call that made it.
"""
from __future__ import annotations

import math
import os

import yaml

from .rules import Violation
from .runner import call_parameters, source_line
from .trace import base

STD = yaml.safe_load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "standards.yaml")))


def _on_grid(x, step, tol=1e-6):
    return abs(x / step - round(x / step)) < tol / step + 1e-9


def drill_standard(d):
    dr = STD["drills"]
    if d <= dr["fine_max"]:
        return _on_grid(d, dr["fine_step"], 1e-3)
    if d <= dr["coarse_max"]:
        return _on_grid(d, dr["coarse_step"], 1e-3)
    return True             # larger holes are bored or interpolated: any size


def hole_name(d):
    for m, c in STD["clearance_medium"].items():
        if abs(d - c) < 1e-3:
            return f"M{m} clearance"
    for m, t in STD["tap_drill"].items():
        if abs(d - t) < 1e-3:
            return f"M{m} tap drill"
    return None


def thread_standard(d, pitch):
    for nom, pitches in STD["metric_threads"].items():
        if abs(d - float(nom)) < 1e-3:
            return any(abs(pitch - p) < 1e-3 for p in pitches), pitches
    return False, None


def profile_corner_radius(prof):
    """Inside-corner radius a pocket of this profile has, or None when it has no corners."""
    if prof is None:
        return None
    v, vals = prof["verb"], prof["values"]
    if v in ("circle", "ellipse", "superellipse"):
        return math.inf
    if v == "slot":
        return vals.get("d", 0) / 2 if vals.get("d") else None
    if v == "rect":
        return float(vals.get("r", 0) or 0)
    if v == "poly":
        return float(vals.get("fillet", 0) or 0)
    if v == "polygon":
        return 0.0
    return None


def _trace(b, c, share=1.0):
    params, literals = call_parameters(b.source, c.line, c.func)
    return [dict(call=c.id, share=share, verb=c.verb, line=c.line, func=c.func,
                 code=source_line(b.source, c.line), params=params, literals=literals[:6])]


def pocket_has_corners(mesh, face_cids, cid):
    """Whether the walls a pocket call made meet at inside corners. A slot open at both ends has
    two facing walls and no corner; a closed pocket's walls turn through several directions."""
    import numpy as np
    walls = np.nonzero(face_cids == cid)[0]
    if len(walls) == 0:
        return True                   # no faces traced to the call: keep the check, conservatively
    n = mesh.face_normals[walls]
    # the pocket floor (if any) faces along the pocket axis; walls are the rest
    ref = n[0]
    dirs = [ref]
    for v in n:
        if all(abs(float(v @ d)) < 0.999 for d in dirs):
            dirs.append(v)
    if len(dirs) <= 1:
        return False
    # remove a single floor direction: walls are what stays perpendicular to it
    for axis in list(dirs):
        side = n[np.abs(n @ axis) < 0.05]
        if len(side) and len(side) < len(n):
            w0 = side[0]
            if all(abs(float(w @ w0)) > 0.999 for w in side):
                return False          # walls on one line, facing each other: no corner
            return True
    return len(dirs) > 2


def checks(b, part_name, measures, mesh=None, face_cids=None):
    """Violations for the part named `part_name` (by process), from the program's calls."""
    out = []
    pname = base(part_name)
    thin = min(measures["bbox"]) if measures.get("bbox") else None
    dr, ml = STD["drilling"], STD["milling"]
    for c in b.calls.values():
        mine = base(c.target) == pname or (c.name and base(c.name) == pname)
        if not mine:
            continue
        v = c.values
        if c.verb == "hole" and v.get("d"):
            d = float(v["d"])
            name = hole_name(d)
            if not drill_standard(d):
                out.append(("cnc_milling", Violation(
                    "cnc_milling", "drill_size", "soft", True, d, None,
                    f"Ø{d:g} mm is not a stock drill size: needs boring, reaming or a special drill"
                    " (round it to a standard size if the fit allows)", None, _trace(b, c))))
            depth = v.get("depth")
            if depth:
                ld = float(depth) / d
                if ld > dr["max_ld"]:
                    sev, msg = "hard", "is not a drilling job"
                elif ld > dr["deep_ld"]:
                    sev, msg = "soft", "needs gun drilling or another deep-hole process"
                elif ld > dr["peck_ld"]:
                    sev, msg = "soft", "needs peck drilling"
                else:
                    sev = None
                if sev:
                    out.append(("cnc_milling", Violation(
                        "cnc_milling", "hole_depth", sev, True, ld, dr["peck_ld"],
                        f"blind hole Ø{d:g} x {float(depth):g} mm deep (L/D {ld:.1f}) {msg}", None, _trace(b, c))))
            if name:
                c.values["_name"] = name
        elif c.verb == "thread" and v.get("d") and v.get("pitch"):
            ok, pitches = thread_standard(float(v["d"]), float(v["pitch"]))
            if not ok:
                hint = (f"standard pitches for M{v['d']:g}: {', '.join(f'{p:g}' for p in pitches)}"
                        if pitches else "not an ISO metric diameter")
                for proc in ("turning", "cnc_milling"):
                    out.append((proc, Violation(
                        proc, "thread_standard", "soft", True, v["pitch"], None,
                        f"thread Ø{v['d']:g} x {v['pitch']:g} is not a standard metric thread ({hint}):"
                        " needs custom tooling", None, _trace(b, c))))
        elif c.verb == "pocket":
            if v.get("depth") and thin and float(v["depth"]) < 0.999 * thin:
                out.append(("wire_edm", Violation(
                    "wire_edm", "blind_pocket", "hard", True, float(v["depth"]), thin,
                    f"blind pocket {float(v['depth']):g} mm deep: a wire must pass right through"
                    " (mill it, or use sinker EDM)", None, _trace(b, c))))
            r = profile_corner_radius(c.profile)
            if r is None or r == math.inf:
                continue
            if mesh is not None and face_cids is not None and not pocket_has_corners(mesh, face_cids, c.id):
                continue
            depth = v.get("depth") or thin
            if not depth:
                continue
            if r <= 1e-6:
                out.append(("cnc_milling", Violation(
                    "cnc_milling", "corner_radius", "hard", True, 0.0, None,
                    "sharp inside corners in a milled pocket: a round cutter cannot make them"
                    " (give the profile a corner radius, or plan sinker EDM)", None, _trace(b, c))))
                continue
            cutter = 2 * r
            ld = float(depth) / cutter
            if ld > ml["corner_ld_hard"]:
                sev, msg = "hard", f"too slender a cutter for {float(depth):g} mm depth"
            elif ld > ml["corner_ld_soft"]:
                sev, msg = "soft", f"needs a long-reach cutter for {float(depth):g} mm depth"
            elif cutter < ml["micro_cutter"]:
                sev, msg = "soft", "needs micro tooling"
            else:
                continue
            need = float(depth) / ml["corner_ld_soft"] / 2
            out.append(("cnc_milling", Violation(
                "cnc_milling", "corner_radius", sev, True, ld, ml["corner_ld_soft"],
                f"inside corner r {r:g} mm means a Ø{cutter:g} mm cutter: {msg} (r ≥ {need:.1f} mm avoids it)",
                None, _trace(b, c))))
    return out
