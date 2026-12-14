# 3. Materials, tolerance and cost

*About 2 minutes.*

## Materials

```bash
processscout materials
```

lists the 22 grades. A part takes its material from the program (`s3d.material(...)`) or from
`--material`, which accepts a grade (`aluminium_6061`), a Sand3D preset (`brass`) or a family
(`polymer`). With no material, every family is allowed and the report adds a table:
*if made in* aluminium 6061, mild steel, stainless 304 and ABS.

## Tolerance and finish

```bash
processscout check examples/cover.py cover --tolerance 0.05 --roughness 0.8
```

Each process shows the tolerance it typically holds (and its best) for this size, and its surface
roughness range. With a requirement, a process that cannot meet it gets a problem (soft: needs
care; hard: needs a finishing step). Here ±0.05 mm is tighter than molding holds on a 90 mm part,
so injection molding drops out and CNC milling ranks first:

```text
1. CNC milling        feasible      holds ±0.059 mm (best ±0.019), Ra 0.8–3.2 µm
2. Injection molding  not feasible  holds ±0.19 mm (best ±0.14), Ra 0.2–1.6 µm
[Injection molding] hard: ±0.05 mm is tighter than this process holds on a 90 mm part (best about ±0.14)
```

## Cost and volume

```bash
processscout check examples/cover.py cover --qty 10000
```

```text
1. Injection molding  feasible   ~$0.96/part at 10000 (one-time $6,342, then $0.33/part; ...)
2. CNC milling        feasible   ~$22.10/part at 10000 (one-time $150, then $22.08/part; ...)
3. FDM                feasible   ~$18.14/part at 10000 (one-time $0, then $18.14/part; ...)
```

Each cost is a one-time part (tooling, pattern, setups) plus a per-part part (material and machine
time). The report also gives the volume at which a tooled process becomes cheaper. **All rates are
placeholders** in `processscout/data/cost.yaml` and `materials.yaml`: use them to compare
processes and find crossovers, not to quote. Put your own rates in those files.
