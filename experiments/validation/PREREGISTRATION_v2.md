# Pre-registration v2: revised expert check (planned, not yet run)

Written after an external review, before any human label has been collected. It does **not**
replace `PREREGISTRATION.md`: that protocol and its frozen key (`blind_key_v011.json`) are kept as
they are, and if it is ever run its results are reported under its own rules. This file registers a
second, improved protocol. Dated by its git commit; not independently time-stamped.

## Why a second protocol

The external review pointed out problems with the first protocol:

- a picture with a bounding box can hide internal features an engineer needs to see;
- with no material or quantity stated, an engineer and the tool may assume different things;
- the first protocol mapped "3D printing only" to "Needs changes", although an engineer may fairly
  answer "Yes" for a part that can already be printed;
- the frozen key belongs to v0.1.1, while the paper describes v0.7.0.

## What is frozen

- Code: ProcessScout v0.7.0, git commit `5a422a33`. File hashes (sha256, first 16 hex, at that commit):
  - processscout/measure.py `994f6dc4af93ef17`
  - processscout/rules.py `b226777f4daf10bd`
  - processscout/runner.py `19c098d468129d5f`
  - processscout/scout.py `ff668a3eec551929`
  - processscout/trace.py `24bc1b799dba0d11`
  - processscout/features.py `4b40b912fd1ae5d9`
- Key: `blind_key_v070.json` (sha256 first 16 hex `5ddf63879c017d75`): the v0.7.0 answers for the same
  50 parts as the first protocol (3 of the 50 differ from the v0.1.1 key in first process or verdict).
- Default rule limits as in `processscout/data/default_rules.yaml` at that commit. Where each comes
  from is in `docs/RULE_SOURCES.md`.

## Sample

1. The same 50 random single-part programs as the first protocol (Sand3D-CAD validation split, seed 2026).
2. If time allows, 100 more drawn the same way from the training split with seed 2027, keyed before
   labelling.
3. Planted defects made by the rater or another engineer, not by the developers, if one is willing:
   30 or more, each with the rule it breaks.

## Procedure

1. Each rater gets, per part, an interactive 3D view (the HTML viewer with all tool output removed),
   the STL file, the overall size, and a stated **material** (aluminium 6061 for metal-looking parts,
   ABS otherwise, as recorded in the key file) and **quantity** (100 parts).
2. For each part the rater records: first-choice process; all other acceptable processes; whether
   it is makeable **as drawn by any process** (Yes / No); whether it is makeable as drawn by a
   **conventional** process (Yes / Needs changes / No); any blocking problem they see, with its
   location; confidence 1–3.
3. Raters work independently and do not see the repository, the website or the paper before
   returning their sheet (the frozen keys are public in the repository).
4. Labels are compared with `blind_key_v070.json` only after the sheet is returned.

## Metrics (decided now)

- First-choice agreement, and acceptable-process agreement (the tool's top process is among the
  rater's acceptable ones).
- Makeable-now agreement: tool `makeable_now_any` vs rater "any process" Yes/No; and
  `makeable_now_conventional` vs rater "conventional" Yes.
- **False feasible rate** (the most important): the tool calls a process feasible when the rater
  names a blocking problem for that process. **False rejection rate**: the tool blocks a process the
  rater accepts as drawn.
- For planted defects: detection (recall), the share of tool findings the rater confirms
  (precision), and whether the tool's first code line and first parameter match the defect.
- Each rate with a 95% Wilson interval; with two or more raters, inter-rater agreement and Cohen's /
  Fleiss' kappa, and tool agreement with each rater.

## What counts as a blind result

No success threshold is fixed. Rates are reported as measured. Any change to `processscout/` after
labels are seen is reported as calibrated, beside the blind rates, never in place of them.

---

## Amendment 1 (2026-12-18, before any human label was collected)

**Why.** A second AI-assisted technical audit (not an independent human review; "external review"
above refers to an AI-assisted audit too) found that `blind_key_v070.json` was made with no material,
so every material family was allowed (37 of its 50 entries list both FDM and LPBF as feasible, which
no single material allows), while raters would be told a material. Step 1 of the procedure also said
the material would be recorded in the key; it was not.

**Change.** Every part is checked, and shown to raters, with the same stated material and quantity:
**aluminium 6061, 100 parts.** None of the 50 programs declares a material, so no per-part choice is
made. `make_key_v070b.py` (same frozen code, commit `5a422a33`) writes:

- `blind_manifest_v070b.json`: id, part, material, quantity (SHA-256 `5696b3c0badd1554`…)
- `blind_key_v070b.json`: the answers to compare (SHA-256 `45564172e7d62161`…)

`blind_key_v070.json` is kept unchanged for the record and will not be used for the comparison.
Step 1 of the procedure now reads "material: aluminium 6061; quantity: 100" for every part.

**Process-specific judgements and the false-feasible denominator.** A process missing from a
rater's preferred list does not mean the rater thinks it cannot make the part. So, in addition to
step 2, for every process that the key lists as feasible or after-edits for a part, and for every
process the rater names, the rater answers: *can this process make the part as drawn, in aluminium
6061, at 100 parts?* (Yes / No / Unsure).

- **False feasible rate** = (part, process) pairs the key calls feasible and the rater answers No,
  divided by all (part, process) pairs the key calls feasible that the rater answered Yes or No.
- **False rejection rate** = pairs the key does not call feasible and the rater answers Yes,
  divided by all such pairs the rater answered Yes or No.
- "Unsure" answers are reported separately and left out of both denominators.

Everything else in this protocol is unchanged.
