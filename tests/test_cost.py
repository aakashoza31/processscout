import os
import pytest

from processscout import cost, materials
from processscout.scout import scout

VAL = os.path.join(os.path.dirname(os.path.dirname(__file__)), "validation", "suite.py")


def test_unit_cost_falls_with_quantity_for_tooled_processes():
    a = scout(VAL, "molded_enclosure", qty=100)["parts"][0]["cost"]["injection_molding"]
    b = scout(VAL, "molded_enclosure", qty=10000)["parts"][0]["cost"]["injection_molding"]
    assert a["fixed"] == b["fixed"] > 1000 and b["unit"] < a["unit"]


def test_crossover():
    lo = dict(fixed=100, per_part=10)
    hi = dict(fixed=10100, per_part=0)
    assert cost.crossover(lo, hi) == 1000
    assert cost.crossover(hi, lo) is None


def test_preset_priced_as_its_grade():
    p = scout(VAL, "bushing")["parts"][0]                    # declares brass
    assert p["cost"]["turning"]["priced_as"].startswith("Brass")


def test_bends_counted_on_folded_parts():
    p = scout(VAL, "l_bracket")["parts"][0]
    assert "1 bend(s)" in p["cost"]["sheet_metal"]["notes"]
    q = scout(VAL, "sheet_cover")["parts"][0]
    assert "4 bend(s)" in q["cost"]["sheet_metal"]["notes"]


def test_ranking_cheapest_for_laser_plate():
    p = scout(VAL, "gasket_plate", qty=500)["parts"][0]["cost"]
    assert p["laser_cutting"]["unit"] < p["cnc_milling"]["unit"]
