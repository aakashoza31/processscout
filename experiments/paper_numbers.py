"""Write every number the paper quotes to paper/numbers.tex, read from the result files.

The paper uses \\V{key}; a key missing here prints a bold ?? in the PDF, so a number can never be
typed by hand. Also writes paper/numbers.json for checking.

    python experiments/paper_numbers.py
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
J = lambda *p: json.load(open(os.path.join(ROOT, *p)))
V = {}


def put(k, v):
    V[k] = v


def fmt_int(n):
    return f"{n:,}".replace(",", "{,}")


def pct(x, d=0):
    return f"{x:.{d}f}"


# ---------- validation suites (v0.7.0) ----------
SUITES = [("dev", "suite"), ("ho", "heldout"), ("hot", "heldout2")]
for key, s in SUITES:
    d = J("validation", "out_v07", s, "summary.json")
    rk = [x for x in d["ranking"] if "hit1" in x]
    put(f"{key}.parts", len(rk))
    put(f"{key}.top1", sum(x["hit1"] for x in rk))
    put(f"{key}.top3", sum(x["hit3"] for x in rk))
    dk = [x for x in d["defects"] if "detected" in x]
    put(f"{key}.defects", len(dk))
    put(f"{key}.detected", sum(x["detected"] for x in dk))
    put(f"{key}.line1", sum(x["line_top1"] for x in dk))
    put(f"{key}.line3", sum(x["line_top3"] for x in dk))
    withp = [x for x in dk if x["param"] is not None]
    put(f"{key}.pdefects", len(withp))
    put(f"{key}.plisted", sum(x["param_found"] for x in withp))
    put(f"{key}.pfirst", sum(bool(x.get("param_first")) for x in withp))
# defects whose planted parameter really is an editable numeric parameter of the entry function
import importlib  # noqa: E402
import inspect  # noqa: E402
sys.path.insert(0, os.path.join(ROOT, "validation"))
for key, s in SUITES:
    mod = importlib.import_module(s)
    d = J("validation", "out_v07", s, "summary.json")
    ed = []
    for x in d["defects"]:
        if x.get("param") is None or "detected" not in x:
            continue
        sig = inspect.signature(getattr(mod, x["part"])).parameters
        if x["param"] in sig and isinstance(sig[x["param"]].default, (int, float)):
            ed.append(x)
    put(f"{key}.pedit", len(ed))
    put(f"{key}.peditlisted", sum(x["param_found"] for x in ed))
    put(f"{key}.peditfirst", sum(bool(x.get("param_first")) for x in ed))
    put(f"{key}.pmissing", ", ".join(sorted(x["param"] for x in d["defects"]
                                            if x.get("param") is not None and "detected" in x and x not in ed)) or "none")
for k in ["defects", "detected", "line1", "line3", "pdefects", "plisted", "pfirst", "parts", "top1",
          "pedit", "peditlisted", "peditfirst"]:
    put(f"all.{k}", sum(V[f"{s}.{k}"] for s, _ in SUITES))

# per-part held-out table
LAB = {"cnc_milling": "CNC milling", "sheet_metal": "Sheet metal", "laser_cutting": "Laser cutting",
       "turning": "Turning", "fdm": "FDM", "injection_molding": "Injection molding", "sand_casting": "Sand casting",
       "sla": "SLA", "lpbf": "LPBF", "wire_edm": "Wire EDM", "die_casting": "Die casting", None: "none"}
NOTE = {"threaded_stud": "lathe features read from the program (fix made after the suite was seen)",
        "ribbed_housing": "no process passes as drawn (ribs taper to 0.47\\,mm); first among after-edits",
        "heat_sink": "accepted alternative"}
tab = []
for key, s in SUITES[1:]:
    d = J("validation", "out_v07", s, "summary.json")
    for x in d["ranking"]:
        name = x["part"].replace("_", " ")
        mark = LAB[x["top1"]] if x["hit1"] else "\\textbf{" + LAB[x["top1"]] + "}"
        tab.append(f"{'Held-out' if s == 'heldout' else 'Held-out 2'} & {name} & {LAB[x['label']]} & {mark} & {NOTE.get(x['part'], '')}\\\\")
head = ["\\begin{tabular}{@{}llllp{5.6cm}@{}}", "\\toprule", "Suite & Part & Intended & First-ranked & Note\\\\", "\\midrule"]
open(os.path.join(ROOT, "paper", "heldout_table.tex"), "w").write(
    "\n".join(head + tab + ["\\bottomrule", "\\end{tabular}"]) + "\n")

# ---------- ablations ----------
a = J("experiments", "ablations.json")
for m in ["hybrid", "tags_only", "geometry_only"]:
    put(f"abl.{m}", a["tracing"][m]["line_at_1"])
put("abl.n", a["tracing"]["hybrid"]["n"])
for v, name in [("ranking_without_program_fit_features", "nofeat"), ("ranking_geometry_only", "geo")]:
    for key, s in SUITES:
        put(f"abl.{name}.{key}", a[v][s]["top1"])
put("edge.with", a["edge"]["with_exclusion"]["spurious_min_wall_on_intended_process"])
put("edge.without", a["edge"]["without_exclusion"]["spurious_min_wall_on_intended_process"])
put("edge.n", a["edge"]["with_exclusion"]["n"])

# ---------- repair v2 ----------
r = J("experiments", "repair_search_v2.json")
rows = r["rows"]
for key, s in [("dev", "development"), ("ho", "held-out"), ("hot", "held-out 2"), ("all", None)]:
    rr = [x for x in rows if s is None or x["suite"] == s]
    fx = [x for x in rr if x["traced_cost"] is not None]
    el = [x for x in rr if x["planted_param"]]
    put(f"rep.{key}.n", len(rr))
    put(f"rep.{key}.fixable", len(fx))
    put(f"rep.{key}.ontarget", sum(x["on_target_fix"] for x in rr))
    put(f"rep.{key}.traced", pct(sum(x["traced_cost"] for x in fx) / len(fx), 1) if fx else "--")
    put(f"rep.{key}.blind", pct(sum(x["blind_cost"] for x in fx) / len(fx), 1) if fx else "--")
    put(f"rep.{key}.eligible", len(el))
    put(f"rep.{key}.pfirst", sum(x["planted_rank_in_trace"] == 1 for x in el))
    put(f"rep.{key}.plisted", sum(x["planted_rank_in_trace"] is not None for x in el))
    put(f"rep.{key}.guarded", sum(bool(x["rejected_by_size_guard"]) for x in rr))
put("rep.factors", ", ".join(f"{f:g}" for f in r["factors"]))
put("rep.box", pct(100 * r["guard_box"]))

# ---------- program vs mesh ----------
p = J("experiments", "out_program_vs_mesh", "summary.json")
put("pvm.programs", p["programs"])
put("pvm.errors", p["errors"])
put("pvm.parts", p["parts"])
put("pvm.sameverdict", p["same_verdict"])
put("pvm.sametop", p["same_top_process"])
put("pvm.samegeo", p["same_geometric_findings"])
put("pvm.detailprog", p["parts_with_detail_findings_program"])
put("pvm.detailmesh", p["parts_with_detail_findings_mesh"])
put("pvm.traced", p["program_violations_traced_to_a_line"].replace("/", " of "))
put("pvm.diffverdict", p["parts"] - p["same_verdict"])
put("pvm.difftop", p["parts"] - p["same_top_process"])
_pairs = [q for l in open(os.path.join(ROOT, "experiments", "out_program_vs_mesh", "pairs.jsonl"))
          for q in json.loads(l)["parts"] if "program" in q]
put("pvm.diffcorner", sum(q["program"]["route"] != q["mesh"]["route"]
                          and ["cnc_milling", "corner_radius"] in q["program"]["rules"]
                          and ["cnc_milling", "corner_radius"] not in q["mesh"]["rules"] for q in _pairs))
put("pvm.diffedm", sum(q["program"]["route"] != q["mesh"]["route"]
                       and ["wire_edm", "blind_pocket"] in q["program"]["rules"]
                       and ["wire_edm", "blind_pocket"] not in q["mesh"]["rules"] for q in _pairs))
put("pvm.amnowtoasis", dict((tuple(k), n) for k, n in p["verdict_changes"]).get(("am_now", "conventional_as_is"), 0))

# ---------- dataset runs ----------
rep = J("experiments", "out_v07", "report.json")
for key, g in [("cad", "Sand3D CAD"), ("am", "Sand3D AutoMate"), ("abc", "ABC sample"),
               ("cadval", "CAD (validation)"), ("cadtrain", "CAD (train)"),
               ("amparts", "AutoMate parts"), ("amasm", "AutoMate assemblies")]:
    if g not in rep:
        continue
    s = rep[g]
    put(f"{key}.programs", fmt_int(s["programs"]))
    put(f"{key}.failed", fmt_int(s["failed"]))
    put(f"{key}.parts", fmt_int(s["parts"]))
    put(f"{key}.nowconv", pct(s["makeable_now_conventional"]))
    put(f"{key}.nowany", pct(s["makeable_now_any"]))
    for rt, k in [("conventional_as_is", "asis"), ("am_now", "amnow"), ("after_edits", "edits"),
                  ("check_units", "units"), ("no_route", "noroute")]:
        put(f"{key}.{k}", pct(s["routes"].get(rt, 0)))
    for pr in ["cnc_milling", "sheet_metal", "laser_cutting", "turning", "fdm", "injection_molding"]:
        put(f"{key}.top.{pr}", pct(s["top"].get(pr, 0)))
    put(f"{key}.traced", pct(s["traced"]))
    put(f"{key}.undercut", pct(s["undercut"]))
    put(f"{key}.unreachable", pct(s["unreachable"]))
    put(f"{key}.minwall", pct(s["min_wall_any"]))
    put(f"{key}.void", fmt_int(s["enclosed_void"]))
    put(f"{key}.watertight", pct(s["watertight"]))
    put(f"{key}.secs", pct(s["seconds_mean"], 2))
    for d, k in [("corner_radius", "corner"), ("drill_size", "drill"), ("hole_depth", "deephole"),
                 ("thread_standard", "thread")]:
        put(f"{key}.det.{k}", fmt_int(s["detail"][d]))
if "Sand3D CAD" in rep and "Sand3D AutoMate" in rep:
    put("sand.programs", fmt_int(rep["Sand3D CAD"]["programs"] + rep["Sand3D AutoMate"]["programs"]))
    put("sand.parts", fmt_int(rep["Sand3D CAD"]["parts"] + rep["Sand3D AutoMate"]["parts"]))
    put("sand.failed", fmt_int(rep["Sand3D CAD"]["failed"] + rep["Sand3D AutoMate"]["failed"]))

# ---------- expert check key ----------
import hashlib  # noqa: E402
key = open(os.path.join(ROOT, "experiments", "validation", "blind_key_v070b.json"), "rb").read()
put("key.sha", hashlib.sha256(key).hexdigest()[:16])

# ---------- tests ----------
import re  # noqa: E402
import glob  # noqa: E402
import subprocess  # noqa: E402
_c = subprocess.run([sys.executable, "-m", "pytest", "--collect-only", "-q"], cwd=ROOT, capture_output=True, text=True)
# 2000 area-weighted thickness samples: expected samples on a 4 mm^2 feature for a 10,000 mm^2 part
put("thin.exp10k", f"{2000 * 4 / 10000:.1f}")
put("tests", int(re.search(r"(\d+) tests? collected", _c.stdout).group(1)))

out = ["% written by experiments/paper_numbers.py -- do not edit by hand"]
out.append(r"\newcommand{\V}[1]{\ifcsname psv@#1\endcsname\csname psv@#1\endcsname\else\textbf{??\detokenize{#1}}\fi}")
for k, v in V.items():
    out.append(rf"\expandafter\def\csname psv@{k}\endcsname{{{v}}}")
open(os.path.join(ROOT, "paper", "numbers.tex"), "w").write("\n".join(out) + "\n")
json.dump(V, open(os.path.join(ROOT, "paper", "numbers.json"), "w"), indent=1)
print(len(V), "numbers written")

# ---------- docs/VALIDATION.md from its template ----------
import re as _re  # noqa: E402
_t = open(os.path.join(ROOT, "docs", "VALIDATION.template.md")).read()
_missing = set()


def _sub(m):
    k = m.group(1)
    if k not in V:
        _missing.add(k)
        return "??" + k
    return str(V[k]).replace("{,}", ",")


open(os.path.join(ROOT, "docs", "VALIDATION.md"), "w").write(_re.sub(r"\{\{([\w.]+)\}\}", _sub, _t))
if _missing:
    print("VALIDATION.md: missing", sorted(_missing))
