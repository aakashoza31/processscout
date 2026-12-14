import pytest
import yaml

from processscout import config, rules


def test_defaults_match_code():
    cfg = config.load()
    th = config.apply(cfg)
    assert th == rules.THRESHOLDS


def test_override_merges(tmp_path):
    f = tmp_path / "shop.yaml"
    f.write_text(yaml.safe_dump({"processes": {"fdm": {"min_wall": 1.2}}}))
    th = config.apply(config.load(str(f)))
    assert th["fdm"]["min_wall"] == 1.2
    assert th["fdm"]["envelope"] == rules.THRESHOLDS["fdm"]["envelope"]
    config.apply(config.load())


def test_unknown_process_rejected(tmp_path):
    f = tmp_path / "bad.yaml"
    f.write_text(yaml.safe_dump({"processes": {"forging": {"x": 1}}}))
    with pytest.raises(ValueError):
        config.load(str(f))
