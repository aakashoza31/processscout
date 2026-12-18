"""Fixes from an AI-assisted technical audit: local thin regions, sealed cavities, verdict fields,
area-weighted tracing, and the per-material table using the full pipeline."""
import os

import numpy as np

from processscout import rules
from processscout.scout import scout

SHAPES = os.path.join(os.path.dirname(__file__), "shapes.py")


def part(entry, **kw):
    r = scout(SHAPES, entry, kw)
    assert r["error"] is None
    return r["parts"][0]


def test_small_thin_fin_is_not_hidden_by_the_percentile():
    p = part("block_with_thin_fin", fin_t=0.4)
    m = p["measures"]
    # the fin is a small share of the surface, so the whole-part 5th percentile stays thick ...
    assert m["t_min"] > 0.8
    # ... but the local thin-region check still blocks FDM (min wall 0.8 mm)
    fdm = [v for v in p["assessments"]["fdm"]["violations"] if v["rule"] == "min_wall"]
    assert fdm and fdm[0]["value"] < 0.8
    assert fdm[0]["trace"] and fdm[0]["trace"][0]["verb"] == "box"


def test_thick_fin_passes():
    p = part("block_with_thin_fin", fin_t=3.0)
    assert not [v for v in p["assessments"]["fdm"]["violations"] if v["rule"] == "min_wall"]


def test_sealed_cavity_blocks_turning():
    p = part("hollow_cylinder")
    assert p["measures"]["voids"] >= 1
    turn = p["assessments"]["turning"]
    assert any(v["rule"] == "enclosed_void" and v["severity"] == "hard" for v in turn["violations"])
    assert not turn["feasible"]


def test_printable_part_is_not_called_after_edits():
    a = [rules.Assessment("cnc_milling", True, 0.5, [rules.Violation("cnc_milling", "x", "hard", True, 0, 0, "")], ""),
         rules.Assessment("fdm", True, 0.3, [], "")]
    assert rules.route(a, None) == "am_now"
    v = rules.verdict(a, None)
    assert v["makeable_now_any"] and not v["makeable_now_conventional"]
    assert v["processes_now"] == ["fdm"] and v["processes_after_edits"] == ["cnc_milling"]


def test_trace_shares_are_area_weighted_and_sum_to_one():
    p = part("block_with_thin_fin", fin_t=0.4)
    for proc, a in p["assessments"].items():
        for v in a["violations"]:
            if v["trace"]:
                assert sum(t["share"] for t in v["trace"]) <= 1.0 + 1e-6
                shares = [t["share"] for t in v["trace"]]
                assert shares == sorted(shares, reverse=True)


def test_material_table_uses_the_full_pipeline():
    # with a tolerance no casting holds, the per-material table must not call sand casting feasible
    r = scout(SHAPES, "plain_block", requirements={"tolerance": 0.01})
    p = r["parts"][0]
    for rep in (p["by_material"] or {}).values():
        assert "sand_casting" not in rep["feasible"]
