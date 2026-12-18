# 5. Whole datasets and your own rules

*Depends on the dataset: several thousand Sand3D programs an hour on two cores.*

## A census

```bash
processscout census my_parts/ --out results/
processscout census sand3d-cad/train-00000-of-00005.parquet --out results/ --batch 25
```

`census` takes a folder (sub-folders included) of programs, STEP or mesh files, or a Sand3D
parquet file (its `entry` column, when present, names the function to call). Programs in a folder
are run as scripts, so they must build their parts at module level, as the Sand3D dataset programs
do. Each program runs in its own worker process, so a program that crashes or hangs is
recorded and the run goes on; `--batch 25` runs 25 programs per worker (faster, same results). A
stopped run picks up where it left off. Results: `results/parts.jsonl` (one line per program) and
`results/summary.json`.

## Your own limits

```bash
processscout rules --out shop.yaml
```

writes every limit to `shop.yaml`, for example:

```yaml
  injection_molding:
    min_wall: 0.8
    max_wall: 4.0
    draft: 0.5
```

Edit the numbers to match your shop, then use them everywhere:

```bash
processscout check examples/cover.py cover --config shop.yaml
processscout census results-folder/ --out results/ --config shop.yaml
```

Unknown processes or keys are rejected, so a typo cannot pass silently.
