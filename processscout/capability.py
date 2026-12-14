"""Tolerance and surface-finish capability: what each process can hold on a part of this size,
and whether it meets a stated requirement."""
from __future__ import annotations

import os

import yaml

from .rules import Violation

PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "capability.yaml")
_CAP = None


def table():
    global _CAP
    if _CAP is None:
        _CAP = yaml.safe_load(open(PATH))["capability"]
    return _CAP


def achievable(process, size_mm):
    """(typical, best) +/- tolerance in mm and (best, typical) Ra in micrometres for a part of size_mm."""
    c = table()[process]
    extra = c.get("per_100mm", 0) * max(size_mm, 0) / 100.0
    return (c["tol_typical"] + extra, c["tol_best"] + extra), tuple(c["ra"])


def check(process, size_mm, tolerance=None, roughness=None):
    """Violations of a stated requirement: +/- `tolerance` mm, Ra `roughness` micrometres."""
    out = []
    (typ, best), (ra_best, ra_typ) = achievable(process, size_mm)
    if tolerance is not None:
        if tolerance < best:
            out.append(Violation(process, "tolerance", "hard", False, tolerance, best,
                                 f"±{tolerance:g} mm is tighter than this process holds on a {size_mm:.0f} mm part "
                                 f"(best about ±{best:.3g}): add a finishing operation"))
        elif tolerance < typ:
            out.append(Violation(process, "tolerance", "soft", False, tolerance, typ,
                                 f"±{tolerance:g} mm needs extra care (typical ±{typ:.3g}, best ±{best:.3g})"))
    if roughness is not None:
        if roughness < ra_best:
            out.append(Violation(process, "roughness", "hard", False, roughness, ra_best,
                                 f"Ra {roughness:g} µm is finer than this process makes (best about Ra {ra_best:g}):"
                                 " add polishing, grinding or machining"))
        elif roughness < ra_typ:
            out.append(Violation(process, "roughness", "soft", False, roughness, ra_typ,
                                 f"Ra {roughness:g} µm needs a fine finish (typical Ra {ra_typ:g})"))
    return out
