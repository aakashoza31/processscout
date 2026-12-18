# ProcessScout

Manufacturability screening for CAD written as code. ProcessScout builds a
[Sand3D](https://github.com/Sandflow-ai/sand3d) program, measures each part, checks it against
eleven manufacturing processes, ranks them, and maps each problem it finds to **candidate** lines of
code and the parameters those lines read (where to look first; the parameter list is not ranked by
blame). It also reads STEP and mesh files (problems then point to CAD faces). For each part it says
which processes can make it now and which after design edits, with tolerance and finish ranges, a
placeholder cost, and an HTML report with a 3D view of each problem. It runs locally, in plain
Python, with no AI model or network service. Research code, version 0.7.0.

"Makeable" means no blocking problem was found under the implemented rules (design-guide rules of
thumb; sources in `docs/RULE_SOURCES.md`). It is a screen, not a production sign-off.

Website and tutorials: https://aakashoza31.github.io/processscout/

## Install

    pip install .               # core
    pip install ".[fast]"       # + Embree ray casting (much faster)
    pip install ".[data]"       # + reading Sand3D parquet datasets
    pip install -e ".[dev]"     # development: editable install and tests
    pip install ".[step]"       # + STEP files (OpenCascade)
    pytest -q                   # 86 tests, a few minutes

Sand3D brings Blender's `bpy` as a dependency and needs Python 3.11 or newer; ProcessScout is
tested on Python 3.13 with Blender 5.2.4. To check only STEP
and mesh files, install with `pip install --no-deps .` and then numpy, scipy, trimesh, rtree,
networkx and pyyaml.

## Use

Worked examples are in `examples/`, with five short tutorials in `docs/tutorials/`.


    processscout check part.py                     # a module-level Sand3D program
    processscout check parts.py bracket            # a program with an entry function
    processscout check part.py --material aluminium_6061 --qty 500 --json report.json
    processscout check part.py --tolerance 0.02 --roughness 0.8   # a requirement: +/- mm and Ra um
    processscout check bracket.step                # a STEP file (needs: pip install processscout[step])
    processscout check scan.stl --units in --split # a mesh in inches; each separate body is a part
    processscout check part.py --html report.html  # one HTML file: the report plus a 3D view of each problem
    processscout census sand3d-cad/validation.parquet --out results/   # a dataset, one subprocess per program
    processscout census abc_sample/ --out results/ # a folder of .py, .step/.stp, .stl, .obj, .ply files
    processscout materials                         # list the material grades
    processscout rules --out my_shop.yaml          # copy the default limits, edit, then --config my_shop.yaml

`check` prints, for each part: size; the processes that can make it now and after edits; a
one-line verdict (conventional as-is; printable now, conventional after edits; after edits; 3D
printing only; check units; no route); the best processes; and each problem with its candidate
lines of code, calls and the parameters they read. For a STEP file there is no code, so each problem points to the CAD faces it
covers (face number in the file, surface type, and radius for cylinders). For a mesh (STL/OBJ) there
are no faces to name, so only the verdict, processes and problems are given. Meshes over 250,000
triangles are simplified before measuring (noted in the report) so they fit on a 4 GB machine. The exact-detail checks
(drill sizes, threads, hole depth, pocket corners) read the program's numbers, so they run on Sand3D
programs only. `census` writes `parts.jsonl` (one line per program) and `summary.json`.

## What it checks

Processes: CNC milling, turning, wire EDM, injection molding, die casting, sand casting, sheet
metal, laser cutting, FDM, SLA, LPBF.
Measurements: wall thickness, draft, undercuts for a two-part tool, tool access along six axes,
overhang and support area, enclosed voids, axisymmetry, through-profile prisms, constant-thickness
sheets, size, and units that look like inches.

Exact details read from the program's own numbers: hole diameters against stock drill sizes (and
which are standard clearance or tap-drill holes), blind-hole depth against diameter, threads against
ISO metric sizes and pitches, and the inside-corner radius of pockets against the cutter it implies
and the pocket depth.

Materials: 22 grades (`processscout/data/materials.yaml`) with density and the processes that use
them. `--material` takes a grade, a Sand3D preset or a family. A part that declares no material is
judged with every family allowed (the most permissive limit, so optimistic), and the report adds a
table of the verdict for aluminium 6061, mild steel, stainless 304 and ABS.

Capability: each process's typical and best tolerance (growing with part size) and surface
roughness (`processscout/data/capability.yaml`). With `--tolerance` and `--roughness` a process that
cannot meet the requirement is flagged (soft: needs care; hard: needs a finishing operation).

Cost: a first-order estimate per process, as a one-time cost (tooling, pattern, set-ups) plus a cost
per part (material and machine time), at the batch size given by `--qty`, with the quantity at which
a tooled process (molding, die casting) becomes cheaper. All rates and prices are indicative
placeholders in `processscout/data/cost.yaml` and `materials.yaml`: the estimate is for ranking
processes and finding crossovers, not for quoting, until it is calibrated against real quotes.

Limits are common design-guide rules of thumb, kept in `processscout/data/default_rules.yaml` and
`processscout/data/standards.yaml`. `docs/RULE_SOURCES.md` gives the source of each one, or says
where it is our own judgement.

## Can be used for

- A first screen of many CAD programs or files: which processes pass the implemented rules, what
  blocks the others, and which line of code or CAD face to look at first.
- Comparing datasets or generators by how makeable their parts are.
- Ranking processes and seeing roughly where tooled processes become cheaper with volume.

## Cannot be used for

- Signing off a part for production, quoting, or replacing a manufacturing engineer's review.
- Tolerance stack-ups, GD&T, structural or process simulation, or repairing the part.
- Trusting the verdicts as expert-level: the independent expert check is still open
  (see `docs/VALIDATION.md`).

## What it does not do (yet)

Exact prices, tolerance stack-ups or GD&T, simulation of any process, or automatic repair. Inside corners
made by `cut` with a box tool (rather than `pocket` with a profile) are not yet checked. Hole, thread
and corner checks are not yet done for STEP or mesh files. See `docs/VALIDATION.md` for what has and has not been
validated.

## Layout

    processscout/      runner (build + call record), measure, rules, trace, scout, config, census, cli
    tests/             verification on primitives, config, regression suite, CLI, determinism
    validation/        hand-written parts with known processes and planted defects
    experiments/       census, ablations, repair study, figures, blind-check packs and pre-registration
    paper/             manuscript draft

## AI use

The code, tests, documentation, validation parts, their labels and the planted defects were written
by Claude (Anthropic), an AI assistant, at the author's direction. The package itself uses no AI
model. No manufacturing engineer has yet checked the validation labels (see `docs/VALIDATION.md`).

MIT licence (see `LICENSE`). To cite ProcessScout, see `CITATION.cff`.
