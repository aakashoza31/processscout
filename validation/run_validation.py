"""Run ProcessScout on the validation suite: ranking accuracy and tracing accuracy."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from processscout.scout import scout, dump
from processscout import rules
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import importlib
SUITE_NAME = os.environ.get("SUITE", "suite")
SUITE = os.path.join(HERE, SUITE_NAME + ".py")
suite = importlib.import_module(SUITE_NAME)

def defect_lines():
    out = {}
    func = None
    for i, line in enumerate(open(SUITE).read().splitlines(), 1):
        m = re.match(r"def (\w+)\(", line)
        if m: func = m.group(1)
        m = re.search(r"# DEFECT: (\w+)(?: for=(\w+))?", line)
        if m: out[m.group(2) or func] = (i, m.group(1))
    return out

def main(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    rows = []
    for name, (label, accept) in suite.ACCEPT.items():
        r = scout(SUITE, name); dump(r, f"{out_dir}/{name}.json")
        if r["error"]: rows.append(dict(part=name, error=r["error"])); continue
        p = r["parts"][0]
        rk = [x["process"] for x in p["ranking"]]
        feas = [x["process"] for x in p["ranking"] if x["feasible"]]
        top1 = feas[0] if feas else (rk[0] if rk else None)
        top3 = (feas + [x for x in rk if x not in feas])[:3]
        rows.append(dict(part=name, label=label, top1=top1, top3=top3, hit1=top1 in accept,
                         hit3=bool(accept & set(top3)), route=p["route"], seconds=r["seconds"]))
    lines = defect_lines()
    drows = []
    for name, (proc, rule, param) in suite.DEFECTS.items():
        r = scout(SUITE, name); dump(r, f"{out_dir}/{name}.json")
        if r["error"]: drows.append(dict(part=name, error=r["error"])); continue
        want = getattr(suite, "DEFECT_PART", {}).get(name)
        p = next((q for q in r["parts"] if want and q["name"] == want), r["parts"][0])
        a = p["assessments"][proc]
        v = [x for x in a["violations"] if x["rule"] == rule]
        exp_line = lines[name][0]
        tr = v[0]["trace"] if v else []
        drows.append(dict(part=name, process=proc, rule=rule, detected=bool(v),
                          expected_line=exp_line, traced=[(t.get("verb"), t.get("line"), t.get("share")) for t in tr],
                          line_top1=bool(tr) and tr[0].get("line") == exp_line,
                          line_top3=any(t.get("line") == exp_line for t in tr),
                          param=param, param_found=(param is None) or any(param in (t.get("params") or {}) for t in tr),
                          param_first=(param is not None and bool(tr) and list((tr[0].get("params") or {}).keys())[:1] == [param]),
                          route=p["route"]))
    json.dump(dict(ranking=rows, defects=drows), open(f"{out_dir}/summary.json", "w"), indent=1)
    for x in rows: print(x)
    for x in drows: print(x)
    ok = [x for x in rows if "hit1" in x]
    print(f"top1 {sum(x['hit1'] for x in ok)}/{len(ok)}  top3 {sum(x['hit3'] for x in ok)}/{len(ok)}")
    dk = [x for x in drows if "detected" in x]
    print(f"defects detected {sum(x['detected'] for x in dk)}/{len(dk)} line@1 {sum(x['line_top1'] for x in dk)} line@3 {sum(x['line_top3'] for x in dk)} param {sum(x['param_found'] for x in dk)}")

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "out_v07", SUITE_NAME))
