# Pre-registration: blind engineer check of ProcessScout on sand3d-cad

Written 2026-12-13, before any engineer label has been seen. Like OpenWAAM's PREREGISTRATION.md
files, this is written by the authors and dated by its git commit; it is not independently
time-stamped.

## What is frozen

- Code: git commit `23e0605` ("rank wire EDM behind feasible milling; dataset rerun").
  No file under `proscout/` may change before the comparison below is run.
- File hashes (sha256, first 16 hex):
  - proscout/measure.py `e70289322efd0a63`
  - proscout/rules.py `c817b78dd01fbda3`
  - proscout/runner.py `7ad6d558f2aa0105`
  - proscout/scout.py `453691b9dfb2036c`
  - proscout/trace.py `c462230a09f7a6e9`
  - experiments/out_dataset/val.jsonl `1139ea25e31e08f0` (tool output on the 1,132 validation programs)
  - experiments/validation/blind_key.json `bb371e999797b0b6` (the tool's answers for the 50 parts)
- Thresholds: `proscout/rules.py` THRESHOLDS as of that commit; no material declared (all families allowed).

## Sample

- Source: Hugging Face `Sandflow/sand3d-cad`, file `data/cad/validation-00000-of-00001.parquet` (1,132 programs).
- The 50 parts: single-part programs from `val.jsonl`, shuffled with `random.Random(2026)`, first 50
  (`experiments/handcheck_blind.py`). The sample was drawn before any label was collected and is not
  re-drawn.

## Procedure

1. The engineer receives `sand3d_blind_check_parts.pdf` (render, part number and size only) and
   `sand3d_blind_check_sheet.xlsx`, with no tool output.
2. For each part the engineer records: first-choice process; other acceptable processes;
   makeable as drawn (Yes / Needs changes / No); confidence 1–3. Guide sheet: small batch (~100),
   sensible material assumed.
3. An earlier, unblinded sheet (`sand3d_handcheck_*`, showing the tool's answers) exists. The
   engineer is asked not to use it. If it was consulted, the results are reported as "not blind".
4. Only after the filled sheet is returned is it compared with `blind_key.json`.
5. A second engineer, if available, labels the same 50 parts independently with the same pack.

## Metrics (decided now)

- Process agreement, strict: tool's first feasible process (or first after-edits process if none
  is feasible, as in `top`) equals the engineer's first choice.
- Process agreement, lenient: tool's `top` is the engineer's first choice or among their other
  acceptable processes.
- Also reported with FDM, SLA and LPBF merged as "3D printing" and turning/milling kept apart.
- Route agreement: tool `conventional_as_is` ↔ "Yes"; `after_edits` or `am_only` ↔ "Needs changes";
  `no_route` ↔ "No"; `check_units` reported separately and excluded from agreement.
- Parts the engineer leaves blank or marks "Other" without a process are counted and reported;
  "Other" counts as disagreement.
- Each rate is given with a 95% Wilson interval. With two engineers: inter-rater agreement and
  Cohen's kappa, and tool agreement with each.
- Agreement by engineer confidence level.

## What counts as a blind pass

No threshold is fixed for success. The paper reports the rates as measured. Any change to
`proscout/` after the labels are seen is reported as calibrated (post-hoc) and its new rates are
shown beside the blind ones, never in place of them.

## Addendum, 2026-12-13 (before any human label was received)

- While packaging, a nondeterminism was found in the frozen version 23e0605: for parts with no
  declared material, the wall-thickness and plate-thickness limits were taken from whichever
  material family a Python set returned first, which depends on the hash seed of the run; the order
  of face tags in tracing depended on it too. Rerunning the 1,132 programs changed the first-ranked
  process of 42 parts (3.7%).
- Fix (v0.1.1): with no material, the most permissive limit of the allowed families is used; tags
  are read in sorted order. A test now checks identical results under three hash seeds.
- The check is re-frozen at v0.1.1, commit 04c0a94 (code) on top of 7cfabc7, before any human label:
  - processscout/measure.py `e70289322efd0a63` (unchanged)
  - processscout/rules.py `dae3757523095f7e`
  - processscout/runner.py `7ad6d558f2aa0105` (unchanged)
  - processscout/scout.py `181d0a2f1955ca68`
  - processscout/trace.py `8530b5ab0f58c596`
  - experiments/out_dataset/v011/parts.jsonl `ffd6e506e42a4cf4`
  - experiments/validation/blind_key_v011.json `0f9a270bd352de47` (same 50 parts, same order;
    1 of the 50 changed answer from the v0.1.0 key)
- Labels from ChatGPT (AI rater, see returned/PROVENANCE.md) had been received and read by the
  developers before this change, but had not been compared with either key. The change is
  unrelated to those labels. The comparison of human labels will use blind_key_v011.json; the
  v0.1.0 key is kept for the record.
- The blind pack shown to raters is unchanged (pictures and sizes only).
