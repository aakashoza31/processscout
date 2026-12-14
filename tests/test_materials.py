import os
import pytest

from processscout import materials
from processscout.scout import scout

VAL = os.path.join(os.path.dirname(os.path.dirname(__file__)), "validation", "suite.py")


def test_resolve_grade_preset_family():
    assert materials.resolve("aluminium_6061").family == "nonferrous"
    assert materials.resolve("glossy_plastic #ffffff").family == "polymer"   # Sand3D preset with colour
    assert materials.resolve("polymer").processes is None
    assert materials.resolve(None) is None
    with pytest.raises(ValueError):
        materials.resolve("unobtainium")


def test_grade_narrows_processes():
    p = scout(VAL, "diecast_housing", material_override="aluminium_a380")["parts"][0]
    assert not p["assessments"]["sheet_metal"]["applicable"]
    assert p["assessments"]["die_casting"]["applicable"]
    assert p["ranking"][0]["process"] == "die_casting"


def test_mass_from_density():
    p = scout(VAL, "stepped_shaft", material_override="steel_1018")["parts"][0]
    assert p["mass_kg"] == pytest.approx(p["measures"]["volume"] * 1e-9 * 7870, rel=1e-3)


def test_undeclared_material_gets_a_table_and_unchanged_verdict():
    b = scout(VAL, "molded_cup", material_override="polymer")["parts"][0]
    import json
    path = os.path.join(os.path.dirname(VAL), "suite.py")
    p = scout(path, "gasket_plate")["parts"][0]          # declares steel: no table
    assert p["by_material"] is None
    q = scout(os.path.join(os.path.dirname(os.path.dirname(__file__)), "tests", "shapes.py"), "plate")["parts"][0]
    assert set(q["by_material"]) == {m.key for m in materials.representative()}
    assert q["by_material"]["aluminium_6061"]["top"] == "laser_cutting"
