# ProcessScout

DfM triage for Sand3D programs: builds a program, measures each part, checks 10 process rule
packs, ranks processes, and traces every violation to the program line and parameters.

    pip install sand3d trimesh rtree embreex manifold3d scipy networkx   # sand3d pulls in bpy
    python -m proscout.scout path/to/program.py entry_function --json report.json

Layout
- proscout/      runner (build + call recorder), measure, rules, trace, scout (CLI)
- validation/    suite.py (22 dev parts + 8 defects), heldout.py (14 parts + 5 defects, written
                 after the rules were frozen at git commit 53264db), run_validation.py
- experiments/   census.py, ablations.py, repair_search.py, figures.py, and their outputs
- paper/         main.tex, refs.bib, figs/

Reproduce: python validation/run_validation.py; SUITE=heldout python validation/run_validation.py
validation/out_heldout; python experiments/census.py (needs the Sand3D repo programs, set
S3D_REPO); python experiments/ablations.py; python experiments/repair_search.py;
python experiments/figures.py.

Before posting: verify every bibliography entry in paper/refs.bib, confirm authors, and add
the repository URL.
