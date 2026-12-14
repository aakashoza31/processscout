# ProcessScout

Manufacturability screening for CAD written as code. ProcessScout builds a
[Sand3D](https://github.com/Sandflow-ai/sand3d) program, measures each part, checks it against
eleven manufacturing processes, ranks them, and traces every problem it finds to the line of code
and the parameters that caused it. It runs locally, in plain Python, with no AI model or network
service. Research code, version 0.2.0.

## Install

    pip install .               # core
    pip install ".[fast]"       # + Embree ray casting (much faster)
    pip install ".[data]"       # + reading Sand3D parquet datasets
    pip install -e ".[dev]"     # development: editable install and tests
    pytest -q                   # 59 tests, about half a minute

Sand3D brings Blender's `bpy` as a dependency.

## Use

    processscout check part.py                     # a module-level Sand3D program
    processscout check parts.py bracket            # a program with an entry function
    processscout check part.py --material aluminium --json report.json
    processscout census sand3d-cad/validation.parquet --out results/   # a dataset, one subprocess per program
    processscout materials                         # list the material grades
    processscout rules --out my_shop.yaml          # copy the default limits, edit, then --config my_shop.yaml

`check` prints, for each part: size, verdict (makeable as-is, after edits, 3D printing only, no
route, check units), the best processes, and each problem with the line of code, the call and the
parameters it reads. `census` writes `parts.jsonl` (one line per program) and `summary.json`.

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

Limits are common design-guide rules of thumb, kept in `processscout/data/default_rules.yaml` and
`processscout/data/standards.yaml`.

## What it does not do (yet)

Cost, tolerances, surface finish, simulation of any process, or automatic repair. Inside corners
made by `cut` with a box tool (rather than `pocket` with a profile) are not yet checked. See `experiments/validation/` for what has and has not been
validated.

## Layout

    processscout/      runner (build + call record), measure, rules, trace, scout, config, census, cli
    tests/             verification on primitives, config, regression suite, CLI, determinism
    validation/        hand-written parts with known processes and planted defects
    experiments/       census, ablations, repair study, figures, blind-check packs and pre-registration
    paper/             manuscript draft

## AI use

The code, tests and documentation were written with the help of Claude (Anthropic). The package
itself uses no AI model.

MIT licence.
