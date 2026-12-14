"""Regression: the development suite and planted defects (results recorded for v0.1)."""
import importlib
import os
import re
import sys

import pytest

from processscout.scout import scout

VAL = os.path.join(os.path.dirname(os.path.dirname(__file__)), "validation")
sys.path.insert(0, VAL)
suite = importlib.import_module("suite")
SUITE = os.path.join(VAL, "suite.py")


def defect_line(name):
    func = None
    for i, line in enumerate(open(SUITE).read().splitlines(), 1):
        m = re.match(r"def (\w+)\(", line)
        if m:
            func = m.group(1)
        if func == name and "# DEFECT:" in line:
            return i


@pytest.mark.parametrize("name", sorted(suite.ACCEPT))
def test_ranking(name):
    label, accept = suite.ACCEPT[name]
    p = scout(SUITE, name)["parts"][0]
    feas = [x["process"] for x in p["ranking"] if x["feasible"]]
    top = feas[0] if feas else p["ranking"][0]["process"]
    assert top in accept


@pytest.mark.parametrize("name", sorted(suite.DEFECTS))
def test_defect_detected(name):
    proc, rule, _ = suite.DEFECTS[name]
    p = scout(SUITE, name)["parts"][0]
    assert any(v["rule"] == rule for v in p["assessments"][proc]["violations"])
