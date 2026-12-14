# Validation

What has been checked, how, and what has not. Each line says whether the rules could have been
tuned on the cases they are scored on.

- **Blind**: rules frozen (git commit) before the cases were scored.
- **Calibrated**: the rules were developed on these cases, so a good score is expected.
- **Partial**: some of the result is blind and some is not, or the check covers only part of the claim.
- **Not validated**: no independent check yet.

| What | Cases | Result | Status |
|---|---|---|---|
| Process ranking, development suite | 22 hand-written Sand3D parts with an author label | 22/22 best process acceptable | Calibrated |
| Process ranking, held-out suite | 14 parts written after the freeze (commit 53264db) | 12/14 at the freeze; 13/14 after one later fix (threaded stud). The remaining miss is an author labelling error (ribbed housing). | Partial |
| Planted defects found, development | 8 parts with one known defect each | 8/8 found; the right code line ranked first 7/8 | Calibrated |
| Planted defects found, held-out | 5 parts with one known defect each | 5/5 found; right line ranked first 5/5 | Blind |
| Traced parameter order | Repair study, 13 defects, 2 hash seeds | Order of the listed parameters depended on the Python hash seed (found while re-running the repair study); fixed in 0.5.2, test added | Pass after fix |
| Same answer every run | 4 suite parts under 3 Python hash seeds (automated test); a census re-run found and fixed 42/1,142 parts that changed before this | Identical results | Pass |
| Runs on a real dataset | Sand3D CAD (24,495 programs) and AutoMate (3,169 programs) | 27,654 of 27,664 built (the 10 failures are inside Sand3D); 31,985 parts checked; 87% of CAD problems traced to a code line | Coverage only (says nothing about correctness) |
| Runs on CAD meshes | 300 random ABC meshes | 300/300 checked on a 4 GB laptop | Coverage only |
| STEP and mesh reading | Generated test files | Sizes, volumes and wall thickness match hand calculation | Unit tests only |
| Agreement with a manufacturing engineer | 50 random Sand3D parts, blind sheet and frozen key ready (`experiments/validation/`) | Not done yet. One sheet was filled by a general-purpose AI model; it is kept as an AI rater only and is not counted as validation. | **Not validated (open)** |
| Tolerance and surface finish values | Handbook-style ranges per process | Not compared with shop data | Not validated |
| Cost estimates | Placeholder rates | Not compared with real quotes | Not validated |

## What the numbers mean

The development and held-out suites were written and labelled by the same author who wrote the
rules. They show the rules do what they were designed to do and catch planted mistakes, not that
their verdicts match an expert. The dataset runs show the tool works at scale and how the verdicts
are spread; they are not an accuracy measure.

## Open item: independent check

The main missing piece is a blind comparison with a practising manufacturing engineer. The
50-part sheet and the frozen answer key (`blind_key_v011.json`, SHA-256 starts `0f9a270bd352de47`)
are ready, with the plan written down beforehand in `PREREGISTRATION.md`. Until that is done, the
verdicts should be read as a first screen.

## ABC compared with Sand3D

Same rules on both sets (Sand3D CAD: 24,797 parts; ABC: 300 meshes). ABC parts come out harder to make:
makeable as-is 50% vs 86%, undercut 72% vs 25%, faces a tool cannot reach 63% vs 14%, best process
3D printing 27% vs 9%. ABC units are unknown (read as mm) and the detail checks do not run on
meshes. Full table: `experiments/out_abc300/compare.md`.
