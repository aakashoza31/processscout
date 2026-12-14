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
