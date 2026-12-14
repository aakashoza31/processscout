"""Verification: measurements on primitives with known answers."""
import os
import numpy as np
import pytest

from processscout.measure import measure
from processscout.runner import build

SHAPES = os.path.join(os.path.dirname(__file__), "shapes.py")


def part(entry, **kw):
    b = build(SHAPES, entry, kw)
    assert b.error is None, b.error
    assert len(b.parts) == 1
    return measure(b.parts[0])


@pytest.mark.parametrize("t", [1.0, 2.0, 4.0])
def test_wall_thickness_of_shelled_box(t):
    m = part("shelled_box", t=t)
    assert m["t_med"] == pytest.approx(t, rel=0.02)
    assert m["watertight"]


def test_plain_block_has_no_draft_and_is_reachable():
    m = part("plain_block")
    assert m["_pull"]["zero_draft"](0.5) > 0.3      # the four sides have zero draft
    assert m["inaccessible"] == 0.0
    assert m["undercut"] == 0.0


def test_tapered_block_draft_is_measured():
    m = part("tapered_block", draft=3.0)
    draft = m["_pull"]["draft"]
    side = (draft > 0.5) & (draft < 30)
    assert np.median(draft[side]) == pytest.approx(3.0, abs=0.3)
    assert m["_pull"]["zero_draft"](0.5) < 0.01


def test_cylinder_is_axisymmetric():
    m = part("cylinder")
    assert m["axisym"] > 0.95
    assert m["turn_D"] == pytest.approx(30, rel=0.05)


def test_plate_is_a_through_prism():
    m = part("plate", t=4.0)
    assert m["prism"]
    assert m["prism_t"] == pytest.approx(4.0, abs=0.01)


def test_closed_shell_is_an_enclosed_void():
    m = part("enclosed_void")
    assert m["voids"] == 1
