"""First-order cost per part, by process: a one-time cost (tooling, patterns, set-ups) shared by
the batch, plus a cost per part (material and machine time). For ranking processes and finding
the quantity where one becomes cheaper than another, not for quoting.
"""
from __future__ import annotations

import math
import os

import numpy as np
import yaml

PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "cost.yaml")
_C = None
AM_POWDER_FACTOR = 10.0          # metal powder for LPBF vs the grade's bar price
FDM_FILAMENT_PER_KG = 25.0
SLA_RESIN_PER_KG = 150.0


def params():
    global _C
    if _C is None:
        _C = yaml.safe_load(open(PATH))
    return _C


def _proj_area(mesh, axis):
    """Area seen along `axis` (mm^2): what a mold or die must cover."""
    a = np.asarray(axis, dtype=float)
    return 0.5 * float(np.sum(np.abs(mesh.face_normals @ a) * mesh.area_faces))


def _wall_area(mesh, axis):
    s = np.abs(mesh.face_normals @ np.asarray(axis, dtype=float))
    return float(mesh.area_faces[s < 0.01].sum())


def _through_holes(mesh):
    try:
        return max(0, int(round((2 - mesh.euler_number) / 2)))
    except Exception:
        return 0


def _bends(mesh):
    """Bends in a constant-thickness sheet: its flat regions (each seen as two large coplanar
    facets, one per side of the sheet) minus one."""
    try:
        areas = np.asarray(mesh.facets_area)
    except Exception:
        return 0
    flats = int(np.sum(areas > 0.05 * mesh.area)) // 2
    return max(0, flats - 1)


def estimate(process, m, grade, qty=100):
    """dict(fixed, per_part, unit, material, notes) in USD, or None when not modelled."""
    P = params()
    c = P["cost"].get(process)
    if c is None or grade is None:
        return None
    mesh = m["_mesh"]
    V = m["volume"]                                   # mm^3
    L, W, H = m["bbox"]
    rho, price = grade.density, grade.price_per_kg or 0.0
    mass = V * 1e-9 * rho
    rate = c.get("rate_per_hour", 0) * P.get("labor_overhead", 1.0) / 60.0   # USD per minute
    fixed = per = mat = 0.0
    notes = []
    if process in ("cnc_milling", "turning", "wire_edm"):
        al = c["stock_allowance_mm"]
        if process == "turning":
            D = (m.get("turn_D") or W) + al
            stock = math.pi / 4 * D * D * (L + al)
        else:
            stock = (L + al) * (W + al) * (H + al)
        mat = stock * 1e-9 * rho * price
        mrr = (grade.mrr_cm3_min or 5) * c.get("mrr_factor", 1.0)
        if process == "wire_edm":
            ax = m.get("_straight_axis")
            cut = _wall_area(mesh, ax) if ax is not None else m["area"] / 2
            minutes = cut / c["cut_mm2_per_min"] + c["handling_min"]
            setups = 1
        else:
            minutes = max(stock - V, 0) / 1000 / mrr + m["area"] / 100 / c["finish_cm2_per_min"] + c["handling_min"]
            setups = max(1, len(m.get("setups") or [])) if process == "cnc_milling" else 1
        per = mat + minutes * rate
        fixed = setups * c["setup_hours"] * 60 * rate
        notes.append(f"{minutes:.1f} min/part, {setups} setup(s)")
    elif process in ("laser_cutting", "sheet_metal"):
        lc = P["cost"]["laser_cutting"]
        if process == "laser_cutting":
            t = m.get("prism_t") or H
            ax = m.get("_prism_axis")
            perim = (_wall_area(mesh, ax) if ax is not None else m["area"] - 2 * V / max(t, 1e-6)) / max(t, 1e-6)
            blank = (L + lc["sheet_allowance_mm"]) * (W + lc["sheet_allowance_mm"])
            bends = 0
        else:
            t = m.get("t_med") or 1.0
            blank_area = m["area"] / 2
            perim = max(m["area"] - 2 * blank_area, 0) / max(t, 1e-6) + 4 * math.sqrt(blank_area)
            blank = blank_area * 1.2
            bends = _bends(mesh)
        speed = lc["speed_mm_min_at_1mm"] / max(t, 0.5)
        pierces = 1 + _through_holes(mesh)
        minutes_laser = perim / speed + pierces * lc["pierce_s"] / 60
        mat = blank * t * 1e-9 * rho * price
        lrate = lc["rate_per_hour"] * P.get("labor_overhead", 1.0) / 60
        per = mat + minutes_laser * lrate + lc["handling_min"] * lrate
        fixed = lc["setup_hours"] * 60 * lrate
        if process == "sheet_metal":
            per += bends * c["bend_min"] * rate + c["handling_min"] * rate
            fixed += bends * c["setup_hours"] * 60 * rate
            notes.append(f"{bends} bend(s)")
        notes.append(f"{perim:.0f} mm cut, {pierces} pierce(s)")
    elif process in ("injection_molding", "die_casting"):
        ax = m.get("pull_axis") or [0, 0, 1]
        Ap = _proj_area(mesh, ax) / 100.0                 # cm^2
        sides = 1 if m.get("undercut", 0) > 0.001 else 0
        fixed = c["tool_base"] + c["tool_per_cm2"] * Ap + sides * c["tool_side_action"]
        if process == "injection_molding":
            t = m.get("t_med") or 2.0
            cycle = c["cycle_base_s"] + c["cooling_s_per_mm2"] * t * t
        else:
            cycle = c["cycle_base_s"] + c["cycle_s_per_kg"] * mass
        mat = mass * (1 + c["scrap"]) * price
        per = mat + cycle / 60 * rate + c.get("trim_min", 0) * rate
        notes.append(f"tool for {Ap:.0f} cm² projected area" + (", side action" if sides else "")
                     + f", {cycle:.0f} s cycle")
    elif process == "sand_casting":
        ax = m.get("pull_axis") or [0, 0, 1]
        Ap = _proj_area(mesh, ax) / 100.0
        fixed = c["pattern_base"] + c["pattern_per_cm2"] * Ap
        mat = mass / c["yield"] * price * c["melt_factor"]
        per = mat + c["mold_per_part"] + c["labor_per_kg"] * mass + c["cleanup_min"] * rate
        notes.append(f"pattern for {Ap:.0f} cm² projected area")
    elif process in ("fdm", "sla", "lpbf"):
        vol = V / 1000 * (1 + (P["cost"]["fdm"]["support_factor"] * m.get("support_frac", 0) if process == "fdm" else 0))
        if process == "fdm":
            hours = vol / c["cm3_per_hour"]
            mat = vol * 1.2e-3 * FDM_FILAMENT_PER_KG
        elif process == "sla":
            hours = max(H / c["mm_per_hour"], vol / c["cm3_per_hour"])
            mat = vol * 1.15e-3 * SLA_RESIN_PER_KG
        else:
            hours = vol / c["cm3_per_hour"] + H / c["mm_per_hour"]
            mat = mass * 1.1 * price * AM_POWDER_FACTOR
        per = mat + hours * c["rate_per_hour"] * P.get("labor_overhead", 1.0) + c["labor_per_part"]
        notes.append(f"{hours:.1f} h of machine time")
    else:
        return None
    return dict(fixed=round(fixed, 2), per_part=round(per, 2), unit=round(per + fixed / max(qty, 1), 2),
                material=round(mat, 2), qty=qty, notes=notes)


def crossover(a, b):
    """Quantity above which estimate `b` (more tooling, cheaper per part) beats `a`, or None."""
    if a is None or b is None or b["per_part"] >= a["per_part"] or b["fixed"] <= a["fixed"]:
        return None
    return int(math.ceil((b["fixed"] - a["fixed"]) / (a["per_part"] - b["per_part"])))
