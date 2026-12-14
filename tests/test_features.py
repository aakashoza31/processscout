"""Exact-detail checks read from the program's numbers."""
import os
import pytest

from processscout import features
from processscout.scout import scout

SHAPES = os.path.join(os.path.dirname(__file__), "shapes.py")


def viol(entry, proc, rule, **kw):
    p = scout(SHAPES, entry, kw)["parts"][0]
    return [v for v in p["assessments"][proc]["violations"] if v["rule"] == rule]


def test_standard_tables():
    assert features.drill_standard(6.6) and features.drill_standard(17.5) and not features.drill_standard(6.65)
    assert features.hole_name(6.6) == "M6 clearance" and features.hole_name(5.0) == "M6 tap drill"
    assert features.thread_standard(12, 1.75)[0] and not features.thread_standard(12, 1.6)[0]


@pytest.mark.parametrize("r,depth,sev", [(0.0, 10, "hard"), (1.0, 20, "hard"), (2.0, 15, "soft"), (5.0, 10, None)])
def test_pocket_corner_radius(r, depth, sev):
    v = viol("pocket_block", "cnc_milling", "corner_radius", r=r, depth=depth)
    if sev is None:
        assert v == []
    else:
        assert len(v) == 1 and v[0]["severity"] == sev
        assert v[0]["trace"][0]["verb"] == "pocket"


def test_profile_placed_with_at_is_followed():
    v = viol("placed_pocket_block", "cnc_milling", "corner_radius", r=1.0, depth=20)
    assert len(v) == 1 and v[0]["severity"] == "hard"


def test_hole_size_and_depth():
    assert viol("drilled_block", "cnc_milling", "drill_size", d=6.6) == []
    assert len(viol("drilled_block", "cnc_milling", "drill_size", d=6.65)) == 1
    deep = viol("drilled_block", "cnc_milling", "hole_depth", d=3.0, depth=40)
    assert len(deep) == 1 and "gun drilling" in deep[0]["message"]
    assert viol("drilled_block", "cnc_milling", "hole_depth", d=6.0, depth=20) == []


def test_thread_standard():
    assert viol("stud", "turning", "thread_standard", d=12, pitch=1.75) == []
    bad = viol("stud", "turning", "thread_standard", d=12, pitch=1.6)
    assert len(bad) == 1 and "1.75" in bad[0]["message"]


def test_slot_open_at_both_ends_has_no_corner():
    assert viol("open_slot_block", "cnc_milling", "corner_radius") == []


def test_slot_open_at_one_end_has_corners():
    assert len(viol("u_slot_block", "cnc_milling", "corner_radius")) == 1


def test_blind_pocket_rules_out_wire_edm():
    v = viol("pocket_block", "wire_edm", "blind_pocket", r=0.0, depth=10)
    assert len(v) == 1 and v[0]["severity"] == "hard"
