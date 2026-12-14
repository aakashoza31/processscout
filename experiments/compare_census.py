"""Compare two census runs (e.g. Sand3D programs vs ABC meshes) side by side.

    python compare_census.py A/parts.jsonl B/parts.jsonl --names Sand3D ABC --out compare.md
"""
import argparse
import json
from collections import Counter

import numpy as np


def load(path):
    rows = [json.loads(l) for l in open(path)]
    parts = [p for r in rows for p in r.get("parts", [])]
    return rows, parts


def stats(rows, parts):
    n = len(parts)
    pct = lambda c: {k: 100 * v / max(n, 1) for k, v in c.items()}
    size = [max(p["bbox"]) for p in parts if p.get("bbox")]
    tmin = [p["t_min"] for p in parts if p.get("t_min") is not None]
    hard = Counter()
    for p in parts:
        seen = set()
        for proc, vs in (p.get("violations") or {}).items():
            for v in vs:
                if v["severity"] == "hard":
                    seen.add(v["rule"])
        hard.update(seen)
    return dict(
        files=len(rows), failed=sum(1 for r in rows if r.get("error")), parts=n,
        watertight=100 * np.mean([bool(p["watertight"]) for p in parts]) if n else 0,
        routes=pct(Counter(p["route"] for p in parts)),
        top=pct(Counter(p["top"] or "none" for p in parts)),
        size_med=float(np.median(size)) if size else None,
        size_q=(float(np.percentile(size, 10)), float(np.percentile(size, 90))) if size else None,
        tmin_med=float(np.median(tmin)) if tmin else None,
        hard=pct(hard),
    )


def table(title, keys, a, b, names, fmt="{:.1f}%"):
    out = [f"\n### {title}\n", f"| | {names[0]} | {names[1]} |", "|---|---:|---:|"]
    for k in keys:
        out.append(f"| {k} | {fmt.format(a.get(k, 0))} | {fmt.format(b.get(k, 0))} |")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("a")
    ap.add_argument("b")
    ap.add_argument("--names", nargs=2, default=["A", "B"])
    ap.add_argument("--out")
    x = ap.parse_args()
    A, B = stats(*load(x.a)), stats(*load(x.b))
    n = x.names
    out = ["## Census comparison", "", f"| | {n[0]} | {n[1]} |", "|---|---:|---:|"]
    out.append(f"| files run | {A['files']} | {B['files']} |")
    out.append(f"| failed to load / timed out | {A['failed']} | {B['failed']} |")
    out.append(f"| parts | {A['parts']} | {B['parts']} |")
    out.append(f"| closed (watertight) solids | {A['watertight']:.1f}% | {B['watertight']:.1f}% |")
    out.append(f"| median largest size, mm (10th–90th pct) | {A['size_med']:.0f} ({A['size_q'][0]:.0f}–{A['size_q'][1]:.0f}) | "
               f"{B['size_med']:.0f} ({B['size_q'][0]:.0f}–{B['size_q'][1]:.0f}) |")
    out.append(f"| median thinnest wall, mm | {A['tmin_med']:.2f} | {B['tmin_med']:.2f} |")
    routes = ["conventional_as_is", "after_edits", "am_only", "no_route", "check_units", "out_of_scope"]
    out += table("Verdict (share of parts)", [r for r in routes if r in A["routes"] or r in B["routes"]],
                 A["routes"], B["routes"], n)
    procs = sorted(set(A["top"]) | set(B["top"]), key=lambda k: -(A["top"].get(k, 0) + B["top"].get(k, 0)))
    out += table("Best process (share of parts)", procs, A["top"], B["top"], n)
    rules = sorted(set(A["hard"]) | set(B["hard"]), key=lambda k: -(A["hard"].get(k, 0) + B["hard"].get(k, 0)))[:12]
    out += table("Parts with a hard problem of this kind, any process (share of parts)", rules, A["hard"], B["hard"], n)
    text = "\n".join(out)
    print(text)
    if x.out:
        open(x.out, "w").write(text + "\n")


if __name__ == "__main__":
    main()
