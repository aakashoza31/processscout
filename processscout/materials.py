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

    def allows(self, process):
        return self.processes is None or process in self.processes


_LIB = None


def library(path=None):
    global _LIB
    if _LIB is None or path:
        data = yaml.safe_load(open(path or PATH))["materials"]
        _LIB = {k: Material(k, v.get("label", k), v["family"], float(v["density"]),
                            frozenset(v.get("processes") or [])) for k, v in data.items()}
        _LIB_REP.clear()
        _LIB_REP.extend(k for k, v in data.items() if v.get("representative"))
    return _LIB


_LIB_REP: list = []


def representative():
    library()
    return [_LIB[k] for k in _LIB_REP]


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
