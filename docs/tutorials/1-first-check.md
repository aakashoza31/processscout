# 1. Check your first part

*About 1 minute.* You need ProcessScout installed with Sand3D (see Install).

`examples/bracket.py` is an aluminium block with a bored hole and a pocket. Two problems are left
in on purpose: a 14.2 mm hole (not a stock drill size) and a pocket with sharp inside corners.

```bash
processscout check examples/bracket.py mounting_block
```

The first argument is the program, the second the function that builds the part. Part of the output:

```text
Part block   material: aluminium
  size 80.0 x 60.0 x 30.0 mm   verdict: printable now; conventional processes need design edits
  makeable now by: LPBF   after edits: CNC milling, Wire EDM, Sand casting, Die casting
  (makeable = no blocking problem found under the implemented rules; not a production sign-off)
  Processes:
    1. LPBF               feasible      fit 0.30   holds ±0.18 mm (best ±0.13), Ra 6.3–12.5 µm
    2. CNC milling        after edits   fit 0.80   holds ±0.058 mm (best ±0.018), Ra 0.8–3.2 µm
  [CNC milling] hard: sharp inside corners in a milled pocket: a round cutter cannot make them
      -> line 13 (pocket, 100% of flagged area): s3d.pocket(b, s3d.at(s3d.rect(30, 20, r=pocket_r), ...
         parameters: pocket_r=0.0, pocket_depth=20, w=80, d=60, h=30
```

How to read it:

- **Verdict.** *Printable now; conventional processes need design edits*: as drawn, only metal 3D
  printing (LPBF) passes every implemented rule, so it is ranked first, at a much higher cost. A
  conventional process (here CNC milling, the best fit) passes once its fixable problems are removed.
  "Makeable" means no blocking problem was found under these design-guide rules; it is not a
  production sign-off.
- **Each problem** says how serious it is (*hard*: the process cannot make it as drawn; *soft*:
  extra cost or risk), then the candidate lines of code that made the flagged faces (ranked by
  flagged area) and the parameters each line reads, in source order. Use them as where to look
  first: here the call reads `pocket_r` directly, but the list is not ranked by blame.

## Fix it

Change the two numbers and check again. From Python:

```python
from processscout.scout import scout
r = scout("examples/bracket.py", "mounting_block", dict(bore=14.0, pocket_r=3.0))
print(r["parts"][0]["route"])       # conventional_as_is
```

With a 14 mm hole and 3 mm corners the block is *makeable as-is* by CNC milling. One soft note
remains: a 3 mm corner radius at 20 mm depth needs a long-reach cutter (3.3 mm would avoid it).
