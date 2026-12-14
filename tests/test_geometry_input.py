"""CAD and mesh input: STL/OBJ through trimesh, STEP through OpenCascade (skipped if OCP is missing)."""
import json
import os

import pytest
import trimesh

from processscout.cli import main
from processscout.scout import scout


def _stl(tmp_path, mesh, name):
    p = str(tmp_path / name)
    mesh.export(p)
    return p


def test_stl_rod_turns(tmp_path):
    p = _stl(tmp_path, trimesh.creation.cylinder(radius=10, height=80, sections=64), "rod.stl")
    r = scout(p, None)
    assert r["error"] is None and r["n_parts"] == 1
    part = r["parts"][0]
    assert abs(part["measures"]["bbox"][0] - 80) < 0.5
    assert part["ranking"][0]["process"] == "turning"


def test_mesh_units_and_split(tmp_path):
    a = trimesh.creation.box((10, 10, 10))
    b = trimesh.creation.box((10, 10, 10))
    b.apply_translation((30, 0, 0))
    p = _stl(tmp_path, trimesh.util.concatenate([a, b]), "two.stl")
    assert scout(p, None, split=True)["n_parts"] == 2
    r = scout(p, None, scale=10.0)
    assert abs(max(r["parts"][0]["measures"]["bbox"]) - 400) < 1


def test_bad_file_is_an_error_not_a_crash(tmp_path):
    p = tmp_path / "junk.step"
    p.write_text("not a step file")
    r = scout(str(p), None)
    assert r["error"] and r["n_parts"] == 0


try:
    from OCP.BRepAlgoAPI import BRepAlgoAPI_Cut
    from OCP.BRepPrimAPI import BRepPrimAPI_MakeBox
    from OCP.gp import gp_Pnt
    from OCP.STEPControl import STEPControl_AsIs, STEPControl_Writer
    HAVE_OCP = True
except ImportError:
    HAVE_OCP = False


def _thin_cup(path):
    o = BRepPrimAPI_MakeBox(50, 50, 30).Shape()
    i = BRepPrimAPI_MakeBox(gp_Pnt(0.4, 0.4, 0.4), 49.2, 49.2, 40).Shape()
    w = STEPControl_Writer()
    w.Transfer(BRepAlgoAPI_Cut(o, i).Shape(), STEPControl_AsIs)
    w.Write(path)


@pytest.mark.skipif(not HAVE_OCP, reason="cadquery-ocp not installed")
def test_step_thin_wall_traced_to_cad_faces(tmp_path):
    p = str(tmp_path / "cup.step")
    _thin_cup(p)
    r = scout(p, None)
    assert r["error"] is None
    part = r["parts"][0]
    m = part["measures"]
    assert m["watertight"]
    assert abs(m["volume"] - (50 * 50 * 30 - 49.2 * 49.2 * 29.6)) < 1.0
    assert abs(m["t_min"] - 0.4) < 0.05
    wall = [v for v in part["assessments"]["injection_molding"]["violations"] if v["rule"] == "min_wall"]
    assert wall and all("brep_face" in t and t["surface"] == "plane" for t in wall[0]["trace"])


@pytest.mark.skipif(not HAVE_OCP, reason="cadquery-ocp not installed")
def test_census_on_cad_folder(tmp_path):
    src = tmp_path / "in"
    src.mkdir()
    _thin_cup(str(src / "cup.step"))
    trimesh.creation.box((20, 20, 20)).export(str(src / "cube.stl"))
    out = tmp_path / "out"
    assert main(["census", str(src), "--out", str(out)]) == 0
    rows = [json.loads(l) for l in open(out / "parts.jsonl")]
    assert sorted(r["id"] for r in rows) == ["cube", "cup"]
    assert all(r["error"] is None for r in rows)


def test_large_mesh_is_simplified(tmp_path, monkeypatch):
    from processscout import geometry_input
    monkeypatch.setattr(geometry_input, "MAX_TRIS", 2000)
    p = _stl(tmp_path, trimesh.creation.icosphere(subdivisions=4, radius=20), "ball.stl")   # 5,120 tris
    r = scout(p, None)
    assert r["error"] is None
    assert r["notes"]["simplified"][0]["from_tris"] == 5120
    assert r["parts"][0]["measures"]["n_tris"] <= 2000
    assert abs(max(r["parts"][0]["measures"]["bbox"]) - 40) < 1
