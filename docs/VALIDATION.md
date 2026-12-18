# Validation

What has been checked, how, and what has not. Every number here is from ProcessScout **v0.7.0**
(rules frozen at git commit `5a422a33`) and is written by `experiments/paper_numbers.py` from the
result files, so it matches the paper. (This file is generated from `docs/VALIDATION.template.md`.)

**Who wrote the test cases.** All validation parts, their labels and the planted defects were
written by the AI assistant (Claude) that also wrote ProcessScout. A blind result below is blind to
the code, not to its author. No manufacturing engineer has checked any of them yet.

- **Calibrated**: the rules were developed on these cases, so a good score is expected.
- **Seen**: frozen for an earlier version, but seen before this one was frozen.
- **Blind to code**: written after the v0.7.0 freeze, labels committed before the first run.
- **Not validated**: no independent check yet.

| What | Cases | Result (v0.7.0) | Status |
|---|---|---|---|
| Process ranking, development | 22 parts | first-ranked process acceptable 22/22 | Calibrated |
| Process ranking, held-out | 14 parts | 14/14 (12/14 when first frozen for v0.6.0) | Seen |
| Process ranking, held-out 2 | 4 parts | 4/4 | Blind to code |
| Planted defects found | 8 / 5 / 9 (dev / held-out / held-out 2) | 8 / 5 / 8 | Calibrated / Seen / Blind to code |
| Planted **line** ranked first | same | 7 / 5 / 6 (all: 18 of 22) | same |
| Planted **parameter** listed / ranked first | defects labelled with a parameter | 15 / 8 of 18; counting only the 16 whose parameter is editable in the entry function: 15 / 8 | same |
| Mapping ablation | 22 defects | planted line first: tags only 19, call record only 13, hybrid 18 | Comparison |
| Program vs. mesh | 500 random Sand3D programs, 501 parts | same verdict 484; all 17 differences involve a pocket-corner finding only the program-specific checks give (7 also a wire-EDM blind pocket) | Comparison |
| One-parameter violation removal (size-guarded) | 22 defects | removable for 6; rebuilds mapped-first 10.7 vs blind 14.4 | Calibrated / Seen / Blind to code |
| Same answer every run | 3 Python hash seeds (automated test) | identical results and parameter order | Pass |
| Dataset screen | Sand3D CAD and AutoMate (27,664 programs), 300 ABC meshes | runs at scale; outcomes in `experiments/out_v07/report.md` | Coverage only |
| Agreement with a manufacturing engineer | 50 random Sand3D parts | protocol v2 preregistered (`experiments/validation/PREREGISTRATION_v2.md`, with Amendment 1: aluminium 6061, 100 parts, per-process yes/no; key `blind_key_v070b.json`, SHA-256 starts `45564172e7d62161`); not done | **Not validated (open)** |
| Tolerance, surface finish, cost | handbook ranges, placeholder rates | not compared with shop data or quotes | Not validated |

## What the numbers mean

- ProcessScout finds the **statement** that made a planted problem well, mostly thanks to Sand3D's
  own face tags. It finds the **parameter** poorly: parameters are listed in source order, not ranked
  by blame, and are not followed into helper functions.
- "Makeable" means no blocking (hard) violation under the implemented rules (design-guide rules of
  thumb, sources in `docs/RULE_SOURCES.md`); soft violations may remain. It is not a production sign-off.
- The thin-wall check adds a sampled thin-area test to the 5th percentile. It is not spatially
  connected, and small features on large parts can get no samples.
- The repair study removes rule violations; it does not check that the part still works.
- The dataset runs show how outcomes are spread under default rules with no declared material
  (optimistic). They are not an accuracy measure.

## Open item: independent check

The main missing piece is a blind comparison with practising manufacturing engineers, following
`PREREGISTRATION_v2.md` (interactive 3D view, stated material and quantity, false-feasible rate as
the main metric). The first protocol (`PREREGISTRATION.md`, key `blind_key_v011.json`) is kept as
it was. One copy of the first sheet was filled by a general-purpose AI model; it is not counted as
validation.

## Version history of results

Earlier releases (v0.6.0 and before) reported numbers from several versions; they are replaced by
the single-version results above. The main changes in v0.7.0 (following an AI-assisted technical audit, not an independent human review): a local
thin-region check (a small thin fin is no longer hidden by the 5th percentile), sealed cavities block
turning, molding, casting and sheet metal, a verdict that separates "printable now" from "after
edits", violations ranked by area, and a size guard in the repair study. More parts now get a
min-wall finding than in v0.6.0.
