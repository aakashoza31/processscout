# ProcessScout

Manufacturability screening for CAD written as code. ProcessScout builds a
[Sand3D](https://github.com/Sandflow-ai/sand3d) program, measures each part, checks it against
eleven manufacturing processes, ranks them, and traces every problem it finds to the line of code
and the parameters that caused it. It runs locally, in plain Python, with no AI model or network
service. Research code, version 0.1.1.

## Install

    pip install .               # core
    pip install ".[fast]"       # + Embree ray casting (much faster)
    pip install ".[data]"       # + reading Sand3D parquet datasets
    pip install -e ".[dev]"     # development: editable install and tests
    pytest -q                   # 44 tests, about half a minute

Sand3D brings Blender's `bpy` as a dependency.

## Use

    processscout check part.py                     # a module-level Sand3D program
    processscout check parts.py bracket            # a program with an entry function
    processscout check part.py --material aluminium --json report.json
    processscout census sand3d-cad/validation.parquet --out results/   # a dataset, one subprocess per program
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

Limits are common design-guide rules of thumb, kept in `processscout/data/default_rules.yaml`.
A material is taken from the program when it declares one; otherwise every material family is
allowed and the most permissive limit is used, so results without a material are optimistic.

## What it does not do (yet)

Cost, tolerances, surface finish, exact fillet radii against cutter size, simulation of any
process, or automatic repair. See `experiments/validation/` for what has and has not been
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
