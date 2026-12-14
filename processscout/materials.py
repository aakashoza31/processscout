"""Material library: grades, their family, density and the processes that use them.

A material can be named three ways: a grade key (`aluminium_6061`), a Sand3D preset
(`aluminium`, `glossy_plastic`: family only), or a family (`polymer`). Only a grade narrows
the processes beyond what the family allows.
"""
from __future__ import annotations

import os
from dataclasses import dataclass

import yaml

from . import rules

PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "materials.yaml")
FAMILY_NAMES = {"ferrous", "nonferrous", "polymer", "wood", "elastomer", "glass", "ceramic", "stone", "soft"}


@dataclass(frozen=True)
class Material:
    key: str | None          # grade key, or None for a preset/family
    label: str
    family: str | None
    density: float | None    # kg/m^3
    processes: frozenset | None   # None: every process the family allows
    price_per_kg: float | None = None   # USD, indicative
    mrr_cm3_min: float | None = None    # machining removal rate, indicative

    def allows(self, process):
        return self.processes is None or process in self.processes


_LIB = None


def library(path=None):
    global _LIB
    if _LIB is None or path:
        data = yaml.safe_load(open(path or PATH))["materials"]
        _LIB = {k: Material(k, v.get("label", k), v["family"], float(v["density"]),
                            frozenset(v.get("processes") or []), v.get("price_per_kg"), v.get("mrr_cm3_min"))
                for k, v in data.items()}
        _LIB_REP.clear()
        _LIB_REP.extend(k for k, v in data.items() if v.get("representative"))
    return _LIB


_LIB_REP: list = []


def representative():
    library()
    return [_LIB[k] for k in _LIB_REP]


FAMILY_DEFAULT = {"nonferrous": "aluminium_6061", "ferrous": "steel_1018", "polymer": "abs", "wood": "plywood_birch"}
PROCESS_DEFAULT = {"cnc_milling": "aluminium_6061", "turning": "aluminium_6061", "wire_edm": "steel_1018",
                   "laser_cutting": "steel_1018", "sheet_metal": "steel_1018", "injection_molding": "abs",
                   "die_casting": "aluminium_a380", "sand_casting": "aluminium_a356", "fdm": "pla",
                   "sla": "sla_resin", "lpbf": "stainless_316l"}
PROCESS_FAMILY_DEFAULT = {("die_casting", "nonferrous"): "aluminium_a380", ("sand_casting", "nonferrous"): "aluminium_a356",
                          ("sand_casting", "ferrous"): "cast_iron_gray", ("lpbf", "ferrous"): "stainless_316l",
                          ("lpbf", "nonferrous"): "titanium_ti6al4v", ("fdm", "polymer"): "pla",
                          ("sla", "polymer"): "sla_resin"}


PRESET_GRADE = {"aluminium": "aluminium_6061", "brass": "brass_c360", "copper": "copper_c110",
                "steel": "steel_1018", "painted_metal": "steel_1018", "brushed_steel": "stainless_304",
                "chrome": "steel_1018", "plastic": "abs", "glossy_plastic": "abs", "oak": "hardwood_oak",
                "walnut": "hardwood_oak", "pine": "plywood_birch", "birch": "plywood_birch"}


def for_cost(mat: "Material | None", process: str) -> "Material | None":
    """The grade a cost estimate for `process` is priced with: the declared grade, else a usual grade
    of the declared family for that process, else the process's usual grade."""
    lib = library()
    if mat is not None and mat.key:
        return mat
    if mat is not None and mat.label in PRESET_GRADE:
        g = lib[PRESET_GRADE[mat.label]]
        if g.allows(process) or (process, g.family) not in PROCESS_FAMILY_DEFAULT:
            return g
    fam = mat.family if mat is not None else None
    if fam is not None:
        key = PROCESS_FAMILY_DEFAULT.get((process, fam))
        if key is None:
            usual = lib[PROCESS_DEFAULT[process]]
            key = usual.key if usual.family == fam else FAMILY_DEFAULT.get(fam)
        return lib[key] if key else None
    return lib[PROCESS_DEFAULT[process]]


def resolve(name: str | None) -> Material | None:
    """The Material a name stands for, or None when no material is given."""
    if not name:
        return None
    lib = library()
    key = name.strip().split()[0].lower()      # Sand3D material names may carry a colour after a space
    key = key.split(".")[0]
    if key in lib:
        return lib[key]
    if key in FAMILY_NAMES:
        return Material(None, key, key, None, None)
    fam = rules.family_of(key)
    if fam is not None:
        return Material(None, key, fam, None, None)
    raise ValueError(f"unknown material {name!r}; grades: {', '.join(sorted(lib))}; "
                     f"families: {', '.join(sorted(FAMILY_NAMES))}; or a Sand3D preset")
