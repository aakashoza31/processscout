# Results from versions before v0.7.0 (superseded)

Kept for the record only. The paper, website and `docs/VALIDATION.md` use the v0.7.0 results in
`experiments/out_v07/`, `validation/out_v07/`, `experiments/repair_search_v2.json`,
`experiments/ablations.json` and `experiments/out_program_vs_mesh/`.

- `out_full/`: Sand3D CAD train split and AutoMate, run with v0.5.3–0.5.4.
- `out_abc300/`: 300 ABC meshes, v0.5.x.
- `repair_search.py/.json`: the first repair study, without a size guard. Some of its "fixes"
  shrank or filled in the whole part; replaced by `repair_search_v2.py`.
