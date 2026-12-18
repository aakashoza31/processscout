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


def test_html_report(tmp_path):
    import trimesh
    from processscout.cli import main as cli_main
    stl = tmp_path / "plate.stl"
    trimesh.creation.box((80, 60, 0.3)).export(str(stl))      # too thin for most processes
    out = tmp_path / "r.html"
    assert cli_main(["check", str(stl), "--html", str(out)]) == 0
    h = out.read_text(encoding="utf-8")
    assert h.startswith("<!DOCTYPE html>") and "const DATA=" in h and "li class='hard click'" in h


def test_census_batch_matches_single(tmp_path):
    import json
    from processscout.census import run
    src = tmp_path / "progs"
    src.mkdir()
    good = "import sand3d as s3d\nb = s3d.box('blk', 40, 30, 10)\n"
    (src / "a.py").write_text(good)
    (src / "b.py").write_text("raise RuntimeError('broken program')\n")
    (src / "c.py").write_text(good.replace("40, 30, 10", "60, 20, 2"))
    items = [dict(id=f, file=str(src / f"{f}.py")) for f in "abc"]
    run(items, str(tmp_path / "one"), workers=1)
    run(items, str(tmp_path / "bat"), workers=1, batch=3)
    load = lambda d: {r["id"]: (r["error"] is None, [p["top"] for p in r["parts"]])
                      for r in map(json.loads, open(tmp_path / d / "parts.jsonl"))}
    assert load("one") == load("bat")
    assert load("bat")["b"][0] is False and load("bat")["a"][0] is True


def test_census_parquet_with_entry_column(tmp_path):
    import json
    import pyarrow as pa
    import pyarrow.parquet as pq
    from processscout.cli import main as cli_main
    prog = "import sand3d as s3d\n\ndef make(w=40):\n    return s3d.box('blk', w, 30, 10)\n"
    pq.write_table(pa.table({"id": ["p1"], "program": [prog], "entry": ["make"]}), str(tmp_path / "d.parquet"))
    assert cli_main(["census", str(tmp_path / "d.parquet"), "--out", str(tmp_path / "o"), "--batch", "2"]) == 0
    r = json.loads(open(tmp_path / "o" / "parts.jsonl").readline())
    assert r["error"] is None and r["n_parts"] == 1


def test_census_parquet_with_empty_entry(tmp_path):
    """CAD datasets have an entry column that is empty (NaN once read by pandas): build at module level."""
    import json
    import pyarrow as pa
    import pyarrow.parquet as pq
    from processscout.cli import main as cli_main
    prog = "import sand3d as s3d\nb = s3d.box('blk', 40, 30, 10)\n"
    pq.write_table(pa.table({"id": ["p1", "p2"], "program": [prog, prog], "entry": [None, ""]}), str(tmp_path / "d.parquet"))
    assert cli_main(["census", str(tmp_path / "d.parquet"), "--out", str(tmp_path / "o"), "--batch", "2"]) == 0
    rows = [json.loads(l) for l in open(tmp_path / "o" / "parts.jsonl")]
    assert all(r["error"] is None and r["n_parts"] == 1 for r in rows)
