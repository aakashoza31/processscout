"""Paper figures, from the experiment outputs and fresh builds."""
import json
import os
import sys
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "validation"))
import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from mpl_toolkits.mplot3d.art3d import Poly3DCollection  # noqa: E402

from processscout import rules  # noqa: E402
from processscout.measure import measure  # noqa: E402
from processscout.runner import build, source_line  # noqa: E402
from processscout.scout import program_features, trace_violation  # noqa: E402
from processscout.trace import Tracer  # noqa: E402

OUT = os.path.join(ROOT, "paper", "figs")
os.makedirs(OUT, exist_ok=True)
plt.rcParams.update({"font.family": "serif", "font.size": 9, "axes.spines.top": False, "axes.spines.right": False})
INK, MUTED, BAD, OK = "#2b2b2b", "#c9ccd1", "#d1495b", "#3d7ea6"


def flagged(program, entry, part_name, proc, rule):
    b = build(program, entry)
    part = next(p for p in b.parts if p.name.startswith(part_name))
    m = measure(part)
    tr = Tracer(b.calls)
    m.update(program_features(part, tr, b, m))
    a = rules.assess(m, proc, rules.family_of(part.material))
    v = next(v for v in a.violations if v.rule == rule)
    t = trace_violation(v, part, tr, b)
    faces = np.asarray(v.faces)
    if faces.ndim == 2:
        faces = faces[:, 0]
    return m["_mesh"], set(int(f) for f in faces), v, t, b


def render(ax, mesh, hot, view=(25, -60), ghost=False):
    tris = mesh.triangles
    n = mesh.face_normals
    light = np.array([0.4, -0.5, 0.75])
    light /= np.linalg.norm(light)
    shade = 0.55 + 0.45 * np.clip(n @ light, 0, 1)
    base = np.array(matplotlib.colors.to_rgb(MUTED))
    red = np.array(matplotlib.colors.to_rgb(BAD))
    cols = np.array([(red if i in hot else base) * s for i, s in enumerate(shade)])
    cols = np.clip(cols, 0, 1)
    if ghost:
        alpha = np.array([1.0 if i in hot else 0.12 for i in range(len(tris))])
        cols = np.concatenate([cols, alpha[:, None]], axis=1)
        order = np.argsort([i in hot for i in range(len(tris))])
        tris, cols = tris[order], cols[order]
    pc = Poly3DCollection(tris, facecolors=cols, edgecolors=cols, linewidths=0.15)
    ax.add_collection3d(pc)
    lo, hi = mesh.bounds
    c, r = (lo + hi) / 2, (hi - lo).max() / 2
    ax.set_xlim(c[0] - r, c[0] + r)
    ax.set_ylim(c[1] - r, c[1] + r)
    ax.set_zlim(c[2] - r, c[2] + r)
    ax.view_init(*view)
    ax.set_axis_off()


def fig_diagnostics():
    V = os.path.join(ROOT, "validation")
    cases = [
        (os.path.join(V, "suite.py"), "molded_enclosure_window_defect", "enclosure", "injection_molding", "undercut",
         (22, -35), "Undercut (molding)"),
        (os.path.join(V, "suite.py"), "pocketed_block_tslot_defect", "block", "cnc_milling", "tool_access",
         (35, -60), "Unreachable (milling)"),
        ("/home/claude/dl/s3drepo/programs/washing_machine.py", "washer", "ring", "injection_molding", "undercut",
         (38, 115), "Undercut (washer door ring)"),
        (os.path.join(V, "heldout.py"), "heat_sink_thin_fin_defect", "heatsink", "die_casting", "min_wall",
         (25, -60), "Thin wall (die casting)"),
    ]
    fig = plt.figure(figsize=(7.0, 2.35))
    info = []
    for i, (prog, entry, pn, proc, rule, view, title) in enumerate(cases):
        mesh, hot, v, t, b = flagged(prog, entry, pn, proc, rule)
        ax = fig.add_subplot(1, 4, i + 1, projection="3d")
        render(ax, mesh, hot, view, ghost=rule == "tool_access")
        top = t[0] if t else {}
        ax.set_title(title, fontsize=8, pad=-2)
        code = top.get("code", "")
        info.append(dict(case=entry, rule=rule, line=top.get("line"), verb=top.get("verb"), code=code,
                         share=top.get("share"), message=v.message))
    fig.subplots_adjust(left=0, right=1, top=0.92, bottom=0, wspace=0)
    fig.savefig(os.path.join(OUT, "diagnostics.pdf"), dpi=300)
    fig.savefig(os.path.join(OUT, "diagnostics.png"), dpi=200)
    json.dump(info, open(os.path.join(OUT, "diagnostics.json"), "w"), indent=1)
    print(json.dumps(info, indent=1))


def fig_census():
    rows = json.load(open(os.path.join(ROOT, "experiments", "out_census", "census_rows.json")))
    for r in rows:
        a, b = r["program"].split(".")
        r["program"] = a if a == b else f"{a}.{b}"
    progs = list(dict.fromkeys(r["program"] for r in rows))
    routes = ["conventional_as_is", "after_edits", "out_of_scope"]
    names = {"conventional_as_is": "as-is", "after_edits": "after edits", "out_of_scope": "out of scope"}
    colors = {"conventional_as_is": OK, "after_edits": "#e8a33d", "out_of_scope": MUTED}
    uniq = [r for r in rows if r["first"]]
    fig, ax = plt.subplots(1, 2, figsize=(7.0, 2.3), gridspec_kw=dict(width_ratios=[1.5, 1]))
    left = np.zeros(len(progs))
    for rt in routes:
        vals = np.array([sum(1 for r in uniq if r["program"] == p and r["route"] == rt) for p in progs])
        ax[0].barh(progs, vals, left=left, color=colors[rt], label=names[rt], height=0.65)
        left += vals
    for i, p in enumerate(progs):
        tot = sum(1 for r in rows if r["program"] == p)
        ax[0].text(left[i] + 0.15, i, f"{int(left[i])} unique / {tot}", va="center", fontsize=7, color=INK)
    ax[0].invert_yaxis()
    ax[0].set_xlabel("unique parts")
    ax[0].legend(frameon=False, fontsize=7, loc="upper center", bbox_to_anchor=(0.5, 1.16), ncol=3)
    ax[0].set_xlim(0, 12)
    c = Counter(r["top"] for r in uniq if r["top"])
    items = sorted(c.items(), key=lambda kv: -kv[1])
    ax[1].barh([rules.LABEL[k] for k, _ in items], [v for _, v in items], color=OK, height=0.65)
    ax[1].invert_yaxis()
    ax[1].set_xlabel("unique parts")
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "census.pdf"))
    fig.savefig(os.path.join(OUT, "census.png"), dpi=200)


def fig_repair():
    rows = json.load(open(os.path.join(ROOT, "experiments", "repair_search.json")))
    fixable = [r for r in rows if r["traced_cost"] is not None]
    labels = [r["defect"].replace("_defect", "").replace("_", " ") for r in fixable]
    x = np.arange(len(fixable))
    fig, ax = plt.subplots(figsize=(7.0, 2.2))
    ax.bar(x - 0.18, [r["blind_cost"] for r in fixable], 0.36, color=MUTED, label="blind order (expected)")
    ax.bar(x + 0.18, [r["traced_cost"] for r in fixable], 0.36, color=OK, label="traced parameter first")
    ax.set_xticks(x)
    ax.set_xticklabels(labels, rotation=20, ha="right", fontsize=7)
    ax.set_ylabel("rebuilds to first fix")
    ax.legend(frameon=False, fontsize=7)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "repair.pdf"))
    fig.savefig(os.path.join(OUT, "repair.png"), dpi=200)


LABEL = {"cnc_milling": "CNC milling", "sheet_metal": "Sheet metal", "laser_cutting": "Laser cutting",
         "turning": "Turning", "fdm": "FDM", "injection_molding": "Inj. molding", "sand_casting": "Sand casting",
         "sla": "SLA", "lpbf": "LPBF", "wire_edm": "Wire EDM", "die_casting": "Die casting", "none": "none"}


def fig_datasets():
    """Sand3D-CAD validation split vs a random ABC sample: verdicts and best process."""
    def load(path):
        if not os.path.exists(path):   # the repository keeps the full run compressed
            import gzip
            name = path.split("/")[-2]
            path = os.path.join(ROOT, "experiments/out_full/results", f"{name}.parts.jsonl.gz")
            return [p for l in gzip.open(path, "rt") for p in json.loads(l).get("parts", [])]
        return [p for l in open(path) for p in json.loads(l).get("parts", [])]
    cad = load(os.path.join(ROOT, "experiments/out_dataset/v030/parts.jsonl")) + \
        load(os.path.join(ROOT, "experiments/out_full/cad_train/parts.jsonl"))
    am = load(os.path.join(ROOT, "experiments/out_full/automate_parts/parts.jsonl")) + \
        load(os.path.join(ROOT, "experiments/out_full/automate/parts.jsonl"))
    abc = load(os.path.join(ROOT, "experiments/out_abc300/parts.jsonl"))
    sets = [(f"Sand3D CAD ({len(cad):,} parts)", cad), (f"Sand3D AutoMate ({len(am):,})", am),
            (f"ABC sample ({len(abc)} meshes)", abc)]
    routes = [("conventional_as_is", "as-is"), ("after_edits", "after edits"), ("check_units", "check units"),
              ("no_route", "no route")]
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.0, 2.5), gridspec_kw=dict(width_ratios=[1, 1.9]))
    col = [OK, "#8fb8d0", BAD]
    wd = 0.27
    x = np.arange(len(routes))
    for k, (name, parts) in enumerate(sets):
        c = Counter(p["route"] for p in parts)
        a1.bar(x + (k - 1) * wd, [100 * c[r] / len(parts) for r, _ in routes], wd, color=col[k], label=name)
    a1.set_xticks(x)
    a1.set_xticklabels([l for _, l in routes], rotation=35, ha="right", fontsize=7)
    a1.set_ylabel("% of parts")
    a1.set_title("Verdict", fontsize=9)
    a1.legend(frameon=False, fontsize=6.5, loc="upper right")
    procs = ["cnc_milling", "sheet_metal", "fdm", "turning", "laser_cutting", "injection_molding", "sand_casting",
             "sla", "wire_edm", "lpbf", "die_casting", "none"]
    x = np.arange(len(procs))
    for k, (name, parts) in enumerate(sets):
        c = Counter(p["top"] or "none" for p in parts)
        a2.bar(x + (k - 1) * wd, [100 * c[q] / len(parts) for q in procs], wd, color=col[k])
    a2.set_xticks(x)
    a2.set_xticklabels([LABEL[q] for q in procs], rotation=35, ha="right", fontsize=7)
    a2.set_title("Best process", fontsize=9)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "datasets.pdf"))
    fig.savefig(os.path.join(OUT, "datasets.png"), dpi=200)


if __name__ == "__main__":
    which = sys.argv[1:] or ["diagnostics", "repair", "datasets"]
    for w in which:
        globals()["fig_" + w]()
