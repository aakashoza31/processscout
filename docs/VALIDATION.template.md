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
| Process ranking, development | {{dev.parts}} parts | first-ranked process acceptable {{dev.top1}}/{{dev.parts}} | Calibrated |
| Process ranking, held-out | {{ho.parts}} parts | {{ho.top1}}/{{ho.parts}} (12/14 when first frozen for v0.6.0) | Seen |
| Process ranking, held-out 2 | {{hot.parts}} parts | {{hot.top1}}/{{hot.parts}} | Blind to code |
| Planted defects found | {{dev.defects}} / {{ho.defects}} / {{hot.defects}} (dev / held-out / held-out 2) | {{dev.detected}} / {{ho.detected}} / {{hot.detected}} | Calibrated / Seen / Blind to code |
| Planted **line** ranked first | same | {{dev.line1}} / {{ho.line1}} / {{hot.line1}} (all: {{all.line1}} of {{all.defects}}) | same |
| Planted **parameter** listed / ranked first | defects labelled with a parameter | {{all.plisted}} / {{all.pfirst}} of {{all.pdefects}}; counting only the {{all.pedit}} whose parameter is editable in the entry function: {{all.peditlisted}} / {{all.peditfirst}} | same |
| Mapping ablation | {{abl.n}} defects | planted line first: tags only {{abl.tags_only}}, call record only {{abl.geometry_only}}, hybrid {{abl.hybrid}} | Comparison |
| Program vs. mesh | {{pvm.programs}} random Sand3D programs, {{pvm.parts}} parts | same verdict {{pvm.sameverdict}}; all {{pvm.diffverdict}} differences involve a pocket-corner finding only the program-specific checks give ({{pvm.diffedm}} also a wire-EDM blind pocket) | Comparison |
| One-parameter violation removal (size-guarded) | {{rep.all.n}} defects | removable for {{rep.all.fixable}}; rebuilds mapped-first {{rep.all.traced}} vs blind {{rep.all.blind}} | Calibrated / Seen / Blind to code |
| Same answer every run | 3 Python hash seeds (automated test) | identical results and parameter order | Pass |
| Dataset screen | Sand3D CAD and AutoMate ({{sand.programs}} programs), 300 ABC meshes | runs at scale; outcomes in `experiments/out_v07/report.md` | Coverage only |
| Agreement with a manufacturing engineer | 50 random Sand3D parts | protocol v2 preregistered (`experiments/validation/PREREGISTRATION_v2.md`, with Amendment 1: aluminium 6061, 100 parts, per-process yes/no; key `blind_key_v070b.json`, SHA-256 starts `{{key.sha}}`); not done | **Not validated (open)** |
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
