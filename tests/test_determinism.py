"""Results must not depend on Python's hash seed (set iteration order)."""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CODE = r'''
import sys, json, hashlib
sys.path.insert(0, sys.argv[1])
from processscout.scout import scout
out = []
for n in ["gasket_plate", "molded_lid_boss_defect", "pocketed_block_tslot_defect", "printed_bracket_thin_defect"]:
    p = scout(sys.argv[1] + "/validation/suite.py", n)["parts"][0]
    out.append((p["route"], [x["process"] for x in p["ranking"]],
                [(v["rule"], v["trace"][0]["line"] if v["trace"] else None)
                 for a in p["assessments"].values() for v in a["violations"]]))
print(hashlib.md5(json.dumps(out).encode()).hexdigest())
'''


def run(seed):
    env = dict(os.environ, PYTHONHASHSEED=str(seed))
    cp = subprocess.run([sys.executable, "-c", CODE, ROOT], capture_output=True, text=True, env=env, cwd="/tmp")
    return cp.stdout.strip().splitlines()[-1]


def test_same_result_for_different_hash_seeds():
    assert run(1) == run(2) == run(99)
