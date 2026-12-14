"""Rule configuration: the defaults ship as data/default_rules.yaml; a user file overrides
any subset of keys (deep merge)."""
from __future__ import annotations

import copy
import os

import yaml

from . import rules

DEFAULT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "default_rules.yaml")


def _merge(base, over):
    for k, v in (over or {}).items():
        if isinstance(v, dict) and isinstance(base.get(k), dict):
            _merge(base[k], v)
        else:
            base[k] = v
    return base


def load(path: str | None = None) -> dict:
    """The full rule set: defaults, with `path` merged over them."""
    cfg = yaml.safe_load(open(DEFAULT))
    if path:
        user = yaml.safe_load(open(path)) or {}
        unknown = set(user) - set(cfg)
        if unknown:
            raise ValueError(f"unknown top-level keys in {path}: {sorted(unknown)}")
        for p in (user.get("processes") or {}):
            if p not in cfg["processes"]:
                raise ValueError(f"unknown process {p!r} in {path}; known: {sorted(cfg['processes'])}")
        _merge(cfg, user)
    return cfg


def apply(cfg: dict) -> dict:
    """Make `cfg` the active rule set; returns the thresholds dict for `scout`."""
    rules.MATERIAL_FAMILY.clear()
    rules.MATERIAL_FAMILY.update(cfg["material_family"])
    for p, fams in cfg["process_families"].items():
        rules.FAMILIES[p] = set(fams)
    th = copy.deepcopy(cfg["processes"])
    if "sheet_ratio" in th.get("sheet_metal", {}):
        th["sheet_metal"]["sheet_ratio"] = tuple(th["sheet_metal"]["sheet_ratio"])
    return th
