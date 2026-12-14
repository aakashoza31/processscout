import os
import pytest

from processscout import capability
from processscout.scout import scout

VAL = os.path.join(os.path.dirname(os.path.dirname(__file__)), "validation", "suite.py")


def test_size_term():
    (t0, b0), _ = capability.achievable("sand_casting", 0)
    (t1, b1), _ = capability.achievable("sand_casting", 200)
    assert t1 == pytest.approx(t0 + 0.6) and b1 == pytest.approx(b0 + 0.6)


def test_requirement_levels():
    assert capability.check("cnc_milling", 50, tolerance=0.1) == []
    soft = capability.check("cnc_milling", 50, tolerance=0.03)
    assert [v.severity for v in soft] == ["soft"]
    hard = capability.check("cnc_milling", 50, tolerance=0.005, roughness=0.1)
    assert [v.severity for v in hard] == ["hard", "hard"]


def test_tight_tolerance_moves_away_from_sand_casting():
    loose = scout(VAL, "sand_cast_body")["parts"][0]
    tight = scout(VAL, "sand_cast_body", requirements={"tolerance": 0.1})["parts"][0]
    assert loose["ranking"][0]["process"] == "sand_casting"
    assert not tight["assessments"]["sand_casting"]["feasible"]


def test_stepped_shaft_is_not_a_wire_cut():
    p = scout(VAL, "stepped_shaft")["parts"][0]
    assert not p["assessments"]["wire_edm"]["applicable"]
    assert p["ranking"][0]["process"] == "turning"
