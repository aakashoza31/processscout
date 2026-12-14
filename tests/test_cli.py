import os
from processscout.cli import main

VAL = os.path.join(os.path.dirname(os.path.dirname(__file__)), "validation")


def test_check_runs(capsys, tmp_path):
    out = tmp_path / "r.json"
    assert main(["check", os.path.join(VAL, "suite.py"), "bushing", "--json", str(out)]) == 0
    assert "Turning" in capsys.readouterr().out
    assert out.exists()


def test_rules_prints_yaml(capsys):
    assert main(["rules"]) == 0
    assert "processes:" in capsys.readouterr().out


def test_census_on_a_folder_with_relative_out(tmp_path, monkeypatch):
    import json, shutil
    src = tmp_path / "progs"
    src.mkdir()
    (src / "plate.py").write_text('import sand3d as s3d\nT = 4.0\np = s3d.extrude("plate", s3d.rect(80, 50), T)\n')
    monkeypatch.chdir(tmp_path)
    assert main(["census", "progs", "--out", "res", "--workers", "1"]) == 0
    s = json.load(open(tmp_path / "res" / "summary.json"))
    assert s["programs"] == 1 and s["failed"] == 0 and s["parts"] == 1
