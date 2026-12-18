"""Process rule packs, applicability and fit, and the route a part gets.

Thresholds are design-guide rules of thumb (see THRESHOLDS); every one can be
overridden per run. A violation is `hard` (the process cannot make the part as it is)
or `soft` (it can, at extra cost or risk), and `fixable` when an edit to the program
can remove it without changing what the part is for.
"""
from __future__ import annotations

import copy
from dataclasses import dataclass, field

import numpy as np

MATERIAL_FAMILY = {
    "steel": "ferrous", "brushed_steel": "ferrous", "chrome": "ferrous", "painted_metal": "ferrous",
    "aluminium": "nonferrous", "brass": "nonferrous", "copper": "nonferrous",
    "plastic": "polymer", "glossy_plastic": "polymer", "rubber": "elastomer",
    "oak": "wood", "walnut": "wood", "pine": "wood", "birch": "wood",
    "glass": "glass", "ceramic": "ceramic", "marble": "stone", "concrete": "stone",
    "fabric": "soft", "velvet": "soft", "leather": "soft", "light": "none",
}
OUT_OF_SCOPE = {"glass", "ceramic", "stone", "soft", "none", "elastomer"}

PROCESSES = ["cnc_milling", "turning", "injection_molding", "die_casting", "sand_casting",
             "sheet_metal", "laser_cutting", "wire_edm", "fdm", "sla", "lpbf"]
CONVENTIONAL = set(PROCESSES[:8])
AM = {"fdm", "sla", "lpbf"}
LABEL = {"cnc_milling": "CNC milling", "turning": "Turning", "injection_molding": "Injection molding",
         "die_casting": "Die casting", "sand_casting": "Sand casting", "sheet_metal": "Sheet metal",
         "laser_cutting": "Laser cutting", "wire_edm": "Wire EDM", "fdm": "FDM", "sla": "SLA", "lpbf": "LPBF"}

FAMILIES = {
    "cnc_milling": {"ferrous", "nonferrous", "polymer", "wood"},
    "turning": {"ferrous", "nonferrous", "polymer", "wood"},
    "injection_molding": {"polymer"},
    "die_casting": {"nonferrous"},
    "sand_casting": {"ferrous", "nonferrous"},
    "sheet_metal": {"ferrous", "nonferrous"},
    "laser_cutting": {"ferrous", "nonferrous", "wood", "polymer"},
    "wire_edm": {"ferrous", "nonferrous"},
    "fdm": {"polymer"},
    "sla": {"polymer"},
    "lpbf": {"ferrous", "nonferrous"},
}

THRESHOLDS = {
    "fdm": dict(min_wall=0.8, envelope=300, support_frac=0.25),
    "sla": dict(min_wall=0.6, envelope=200, support_frac=0.25),
    "lpbf": dict(min_wall=0.4, envelope=300, support_frac=0.15),
    "cnc_milling": dict(min_wall={"ferrous": 0.8, "nonferrous": 0.8, "polymer": 1.5, "wood": 3.0},
                        envelope=1000, inaccessible=0.02, max_setups=3),
    "turning": dict(axisym=0.9, max_D=400, max_L=1500, slender_LD=8,
                    min_wall={"ferrous": 0.8, "nonferrous": 0.8, "polymer": 1.5, "wood": 3.0}),
    "injection_molding": dict(min_wall=0.8, max_wall=4.0, wall_cv=0.5, draft=0.5, draft_frac=0.05,
                              undercut=0.01, envelope=600),
    "die_casting": dict(min_wall=1.0, max_wall=6.0, draft=0.5, draft_frac=0.05, undercut=0.01, envelope=600),
    "sand_casting": dict(min_wall=3.0, draft=1.0, draft_frac=0.10, undercut=0.05, envelope=3000),
    "sheet_metal": dict(min_t=0.5, max_t=6.0, t_cv=0.2, sheet_ratio=(0.6, 1.5), envelope=3000),
    "laser_cutting": dict(max_t={"ferrous": 20, "nonferrous": 12, "wood": 25, "polymer": 20}, envelope=3000),
    "wire_edm": dict(max_t=300, envelope=600, min_wall=0.2, straight_frac=0.9),
}


@dataclass
class Violation:
    process: str
    rule: str
    severity: str          # hard | soft
    fixable: bool
    value: float | None
    limit: float | None
    message: str
    faces: np.ndarray | None = None
    trace: list = field(default_factory=list)


@dataclass
class Assessment:
    process: str
    applicable: bool
    fit: float
    violations: list
    reason: str = ""

    @property
    def hard(self):
        return [v for v in self.violations if v.severity == "hard"]

    @property
    def feasible(self):
        return self.applicable and not self.hard

    @property
    def feasible_after_edits(self):
        return self.applicable and all(v.fixable for v in self.hard)


def family_of(material):
    if material is None:
        return None
    base = material.split(".")[0]
    for k, f in MATERIAL_FAMILY.items():
        if base == k or base.startswith(k):
            return f
    return None


def _val(x, fam, unknown=min):
    """A per-family limit. With no declared material (fam None) every family is allowed, so the
    most permissive value is used (`unknown` = min for a lower limit, max for an upper one)."""
    if not isinstance(x, dict):
        return x
    if fam is None:
        return unknown(x.values())
    return x.get(fam, min(x.values()))


def _thin_faces(m, limit):
    th = m["_thick"]
    if not len(th["t"]):
        return None
    sel = th["t"] < limit
    return np.stack([th["faces"][sel], th["hit"][sel]], axis=1)       # (face, opposite face) pairs


THIN_REGION = dict(min_samples=3, min_area=4.0)   # a thin region counts when >= 3 samples and >= 4 mm²


def _min_wall(m, limit):
    """(value, message, faces) when a wall is thinner than `limit`, else None.

    Two tests, either one flags: the 5th-percentile thickness of the whole part (robust to a stray
    ray) is below the limit, OR a local thin region is: at least THIN_REGION['min_samples'] samples
    below the limit covering an estimated THIN_REGION['min_area'] mm² or more. The second test stops a
    small thin feature (a rib on a large block) from hiding below the 5th percentile."""
    th = m["_thick"]
    t = th["t"]
    if not len(t):
        return None
    thin = t < limit
    n_thin = int(thin.sum())
    area_thin = float(n_thin / len(t) * m["area"])          # samples are area-weighted
    global_low = m["t_min"] is not None and m["t_min"] < limit
    local_low = n_thin >= THIN_REGION["min_samples"] and area_thin >= THIN_REGION["min_area"]
    if not (global_low or local_low):
        return None
    tt = np.sort(t[thin])
    val = float(tt[min(2, len(tt) - 1)]) if len(tt) else float(m["t_min"])   # 3rd thinnest: not one stray ray
    where = (f" over about {area_thin:.0f} mm² ({100 * n_thin / len(t):.1f}% of the surface)"
             if not global_low else "")
    return val, f"wall {val:.2f} mm below {limit} mm{where}", _thin_faces(m, limit)


def _thick_faces(m, limit):
    th = m["_thick"]
    if not len(th["t"]):
        return None
    sel = th["t"] > limit
    return np.stack([th["faces"][sel], th["hit"][sel]], axis=1)


def _zero_draft_faces(m, limit):
    p = m["_pull"]
    return np.unique(p["faces"][p["draft"] < limit])


def _zero_draft_frac(m, limit):
    return m["_pull"]["zero_draft"](limit)


def _locks(frac, area, th):
    """An undercut or an unreachable region matters by its size, not only its share."""
    return frac > th or area > 25.0


def assess(m, process, family, th=None, grade=None):
    th = th or THRESHOLDS[process]
    V = []
    fam_ok = family is None or family in FAMILIES[process]
    fam = family          # None: no material declared; limits take their most permissive value
    size = m["bbox"][0]
    t_min, t_med, t_cv = m["t_min"], m["t_med"], m["t_cv"]
    applicable, reason, fit = True, "", 0.0

    def add(rule, sev, fix, val, lim, msg, faces=None):
        V.append(Violation(process, rule, sev, fix, val, lim, msg, faces))

    if not m["watertight"]:
        add("watertight", "hard", True, None, None, "surface is not closed: no solid to make", None)
    if t_med is None:
        add("thickness", "hard", True, None, None, "no wall could be measured", None)

    if process in AM:
        if size > th["envelope"]:
            add("envelope", "hard", False, size, th["envelope"], f"{size:.0f} mm exceeds the build volume")
        mw = _min_wall(m, th["min_wall"])
        if mw:
            add("min_wall", "hard", True, mw[0], th["min_wall"], mw[1], mw[2])
        if m["support_frac"] > th["support_frac"]:
            add("supports", "soft", True, m["support_frac"], th["support_frac"],
                f"{100 * m['support_frac']:.0f}% of the surface needs support", m["_overhang"]["overhang_faces"])
        if process in ("sla", "lpbf") and m["voids"] > 0:
            add("trapped_volume", "soft", True, m["voids"], 0, "enclosed void traps resin/powder: add drain holes")
        fit = 0.3 + 0.4 * min(1.0, 5 * max(m["inaccessible"], m["undercut"])) + 0.4 * m.get("freeform", 0.0)
    elif process == "cnc_milling":
        wl = _val(th["min_wall"], fam)
        if size > th["envelope"]:
            add("envelope", "hard", False, size, th["envelope"], f"{size:.0f} mm exceeds a typical mill")
        mw = _min_wall(m, wl)
        if mw:
            add("min_wall", "hard", True, mw[0], wl, mw[1], mw[2])
        if _locks(m["inaccessible"], m["inaccessible_area"], th["inaccessible"]):
            add("tool_access", "hard", True, m["inaccessible"], th["inaccessible"],
                f"{m['inaccessible_area']:.0f} mm² ({100 * m['inaccessible']:.1f}%) unreachable along any axis",
                m["_cnc"]["inaccessible_faces"])
        if t_med is not None and t_med > 50 and m["volume"] > 5e6:
            add("solid_bulk", "soft", True, t_med, 50, f"solid {m['volume'] / 1e6:.0f} L block, walls {t_med:.0f} mm: "
                "most of the stock is machined to keep, not to remove; likely should be a shell")
        if m["voids"] > 0:
            add("enclosed_void", "hard", True, m["voids"], 0, "an enclosed void no tool can reach")
        if len(m["setups"]) > th["max_setups"]:
            add("setups", "soft", True, len(m["setups"]), th["max_setups"], f"{len(m['setups'])} setups")
        fit = (0.6 + (0.2 if len(m["setups"]) <= 2 else 0) - 0.3 * max(0.0, m["axisym"] - 0.8) / 0.2
               - 0.4 * max(0.0, m["removal"] - 0.5) / 0.5 - 0.4 * m.get("freeform", 0.0))
    elif process == "turning":
        if m["axisym"] < th["axisym"] and m.get("lathe", 0) < 0.5:
            applicable, reason = False, f"not turned: {100 * m['axisym']:.0f}% axisymmetric"
        wl = _val(th["min_wall"], fam)
        if m["turn_D"] > th["max_D"] or m["bbox"][0] > th["max_L"]:
            add("envelope", "hard", False, m["turn_D"], th["max_D"], f"Ø{m['turn_D']:.0f} mm too large for a lathe")
        mw = _min_wall(m, wl)
        if mw:
            add("min_wall", "hard", True, mw[0], wl, mw[1], mw[2])
        if m["turn_LD"] and m["turn_LD"] > th["slender_LD"]:
            add("slender", "soft", True, m["turn_LD"], th["slender_LD"], f"L/D {m['turn_LD']:.1f}: needs a steady rest")
        fit = float(np.clip((max(m["axisym"], m.get("lathe", 0)) - 0.6) / 0.35, 0, 1))
        if t_med is not None and m["turn_D"] and t_med < 0.05 * m["turn_D"]:
            fit *= 0.5          # a thin-walled shell of revolution: spun, molded or drawn rather than turned
    elif process in ("injection_molding", "die_casting", "sand_casting"):
        if size > th["envelope"]:
            add("envelope", "hard", False, size, th["envelope"], f"{size:.0f} mm exceeds a typical tool")
        mw = _min_wall(m, th["min_wall"])
        if mw:
            add("min_wall", "hard", True, mw[0], th["min_wall"], mw[1], mw[2])
        if "max_wall" in th and len(m["_thick"]["t"]):
            tt = m["_thick"]["t"]
            thick = float(np.mean(tt > th["max_wall"]))
            if thick > 0.02:
                add("max_wall", "hard", True, float(np.percentile(tt, 95)), th["max_wall"],
                    f"{100 * thick:.0f}% of the surface sits on sections thicker than {th['max_wall']} mm "
                    f"(up to {np.percentile(tt, 95):.1f} mm): sinks and long cycles; core it out",
                    _thick_faces(m, th["max_wall"]))
        if "wall_cv" in th and t_cv is not None and t_cv > th["wall_cv"]:
            add("wall_uniformity", "soft", True, t_cv, th["wall_cv"], f"wall varies (CV {t_cv:.2f})")
        zd = _zero_draft_frac(m, th["draft"])
        if zd > th["draft_frac"]:
            add("draft", "hard", True, zd, th["draft_frac"],
                f"{100 * zd:.0f}% of the surface has < {th['draft']}° draft", _zero_draft_faces(m, th["draft"]))
        if _locks(m["undercut"], m["undercut_area"], th["undercut"]):
            sev = "soft" if process == "sand_casting" else "hard"
            add("undercut", sev, True, m["undercut"], th["undercut"],
                f"{m['undercut_area']:.0f} mm² ({100 * m['undercut']:.1f}%) of the surface locks the tool (undercut)" +
                (": needs cores" if sev == "soft" else ": side action or redesign"),
                m["_pull"]["undercut_faces"])
        thin_ok = t_med is not None and t_med <= th.get("max_wall", 1e9)
        fit = {"injection_molding": 0.85, "die_casting": 0.7, "sand_casting": 0.45}[process] * (1.0 if thin_ok else 0.6)
        if zd < 0.05:
            fit += 0.15         # drafted walls: the geometry was drawn for a tool that opens
    elif process == "sheet_metal":
        sheetlike = (t_med is not None and th["min_t"] <= t_med <= th["max_t"] and t_cv is not None
                     and t_cv <= th["t_cv"] and m["sheet_ratio"] is not None
                     and th["sheet_ratio"][0] <= m["sheet_ratio"] <= th["sheet_ratio"][1]
                     and m["bbox"][1] > 5 * t_med)
        if not sheetlike:
            applicable, reason = False, "not a constant-thickness sheet"
        if size > th["envelope"]:
            add("envelope", "hard", False, size, th["envelope"], f"{size:.0f} mm exceeds a typical brake")
        fit = 0.85 if not m["prism"] else 0.6
    elif process == "wire_edm":
        # a straight wire cuts a profile through the part: most of the surface must run
        # along one axis (walls) or face it (caps); side holes are drilled after
        if m.get("straight_frac", 0) < th["straight_frac"] or not m.get("wire_through", True):
            applicable, reason = False, "not a through profile a straight wire can cut"
        elif (m.get("straight_t") or 0) > th["max_t"]:
            add("thickness", "hard", False, m["straight_t"], th["max_t"], f"{m['straight_t']:.0f} mm too tall for a wire cut")
        if size > th["envelope"]:
            add("envelope", "hard", False, size, th["envelope"], f"{size:.0f} mm exceeds a wire EDM table")
        if m.get("wire_blocked_area", 0) > 25.0:
            add("wire_access", "hard", True, m["wire_blocked_area"], 25.0,
                f"{m['wire_blocked_area']:.0f} mm² enclosed or curved across the wire: no straight cut reaches it",
                m["_wire_blocked_faces"])
        if m["voids"] > 0:
            add("enclosed_void", "hard", True, m["voids"], 0, "an enclosed void no wire can reach")
        mw = _min_wall(m, th["min_wall"])
        if mw:
            add("min_wall", "hard", True, mw[0], th["min_wall"], mw[1], mw[2])
        fit = 0.5            # slower and dearer than milling: chosen when milling cannot reach
    elif process == "laser_cutting":
        tl = _val(th["max_t"], fam, unknown=max)
        if not m["prism"]:
            applicable, reason = False, "not a through-profile plate"
        elif m["prism_t"] > tl:
            add("thickness", "hard", False, m["prism_t"], tl, f"{m['prism_t']:.1f} mm plate is too thick to cut")
        if size > th["envelope"]:
            add("envelope", "hard", False, size, th["envelope"], f"{size:.0f} mm exceeds a cutting bed")
        fit = 0.9 if m["prism"] and (m["prism_t"] or 99) <= tl else 0.0
    if process in CONVENTIONAL and process not in ("cnc_milling", "wire_edm") and m["voids"] > 0:
        # a sealed internal cavity: no turning tool, mold core, casting core or sheet can form it
        add("enclosed_void", "hard", True, m["voids"], 0, "a sealed internal cavity this process cannot form")
    if grade is not None and not grade.allows(process):
        applicable, reason = False, f"{grade.label} is not normally processed by {LABEL[process]}"
    if not fam_ok:
        applicable, reason = False, f"material family {family} not processed by {LABEL[process]}"
    return Assessment(process, applicable, float(fit), V, reason)


def route(assessments, family, m=None):
    """The part's verdict. Anything makeable now comes first, so a part that can already be
    printed is never reported as needing edits:

    conventional_as_is  a conventional process has no blocking violation as drawn
    am_now              only additive processes have none as drawn; a conventional one would after edits
    am_only             only additive processes have none, and no conventional one does even after edits
    after_edits         nothing as drawn; some process after fixable edits
    no_route / check_units / out_of_scope

    "No blocking violation" means none under the implemented rules, not a guarantee."""
    if m is not None and m.get("units_suspect"):
        return "check_units"
    if family in OUT_OF_SCOPE:
        return "out_of_scope"
    conv = [a for a in assessments if a.process in CONVENTIONAL]
    if any(a.feasible for a in conv):
        return "conventional_as_is"
    if any(a.feasible for a in assessments if a.process in AM):
        return "am_now" if any(a.feasible_after_edits for a in conv) else "am_only"
    if any(a.feasible_after_edits for a in assessments):
        return "after_edits"
    return "no_route"


def verdict(assessments, family, m=None):
    """The verdict split into the questions a user actually asks."""
    conv = [a for a in assessments if a.process in CONVENTIONAL]
    return dict(route=route(assessments, family, m),
                makeable_now_any=any(a.feasible for a in assessments),
                makeable_now_conventional=any(a.feasible for a in conv),
                processes_now=[a.process for a in rank(assessments) if a.feasible],
                processes_after_edits=[a.process for a in rank(assessments) if not a.feasible and a.feasible_after_edits])


def rank(assessments):
    milled = any(a.process == "cnc_milling" and a.feasible for a in assessments)

    def key(a):
        # wire EDM is the fallback for what milling cannot reach, never ahead of a feasible mill
        demote = 1 if (a.process == "wire_edm" and milled) else 0
        return (0 if a.feasible else 1 if a.feasible_after_edits else 2, demote, -a.fit,
                sum(v.severity == "soft" for v in a.violations))
    return sorted([a for a in assessments if a.applicable], key=key)


def thresholds(overrides=None):
    t = copy.deepcopy(THRESHOLDS)
    for p, d in (overrides or {}).items():
        t[p].update(d)
    return t
