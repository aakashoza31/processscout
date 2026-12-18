# Where each rule limit comes from

Almost every limit lives in `processscout/data/default_rules.yaml` and `standards.yaml` and can be
replaced with a shop's own values. The exceptions are the two settings of the sampled thin-area test
(at least 3 samples and 4 mm²), which are set in `processscout/rules.py` (`THIN_REGION`) and are the
author's choice. This table says where each default comes from. **Public design guide**
means a manufacturer's published guideline (pages opened December 2026). **Author's choice** means
no single public source was found: the value is a judgement and should be reviewed by a
manufacturing engineer. These are design-guide rules of thumb, not a supplier's capability.

| Process | Limit (default) | Source | Note |
| --- | --- | --- | --- |
| CNC milling | Min wall 0.8 mm metal, 1.5 mm plastic | [Hubs CNC design guide](https://www.hubs.com/knowledge-base/how-design-parts-cnc-machining/); [Protolabs CNC tips](https://www.protolabs.com/media/4umidnlv/pl_how_to_speed_up_cnc_machining_en_2023-1.pdf) | Hubs gives 0.5 / 1.0 mm as feasible |
| CNC milling | Inside corner radius ≥ ⅓ of pocket depth (soft above cutter L/D 3, hard above 6; sharp corner hard) | [Hubs CNC design guide](https://www.hubs.com/knowledge-base/how-design-parts-cnc-machining/); [DFMXpress deep pockets (L/D ≤ 3)](https://help.solidworks.com/2019/English/SolidWorks/dfmxpress/c_rules_mill_deep_pockets_slots.htm) | Hard limit at L/D 6 is the author's choice |
| CNC milling | Min wall 3 mm for wood | Author's choice | |
| CNC milling | Unreachable area > 2% or > 25 mm²; > 3 setups (soft) | Author's choice | Line-of-sight only; tool size ignored |
| Drilling | Blind hole depth/diameter: soft above 5 and 10, hard above 20 | [Hubs CNC design guide](https://www.hubs.com/knowledge-base/how-design-parts-cnc-machining/) (recommended 4×, typical 10×, feasible 40×) | Our hard limit (20×) is stricter than Hubs' feasible 40× |
| Drilling | Stock drill sizes: 0.1 mm steps to 13 mm, 0.5 mm steps to 20 mm | Metric jobber-drill series (common stock) | |
| Threads | ISO 261 metric sizes and pitches | ISO 261 | |
| Turning | Axisymmetry ≥ 0.9; Ø ≤ 400 mm, L ≤ 1500 mm; L/D > 8 soft | Author's choice | |
| Injection molding | Wall 0.8–4.0 mm | [Protolabs molding guidelines](https://protolabs.com/services/injection-molding/plastic-injection-molding/design-guidelines) (general rule 1.0–3.6 mm; by resin, e.g. acetal 0.64–3.05, ABS 1.14–3.56 mm) | Our range is a little wider than Protolabs' general rule |
| Injection molding | Draft ≥ 0.5° on vertical faces | [Protolabs](https://www.protolabs.com/resources/design-tips/navigating-manufacturing-analysis/) ("0.5 degree of draft on all vertical faces") | |
| Injection molding, die casting | Undercut > 1% or > 25 mm² | Author's choice | Side actions are not modelled |
| Die casting | Wall 1.0–6.0 mm; draft 0.5° | [Die casting (aluminium min. section 0.89 mm, draft ~0.6°)](https://en.wikipedia.org/wiki/Die_casting); [zinc die-casting design rules (few parts above 6 mm)](https://diecasting.zinc.org/properties/en/design/eng_prop_d_design-rules/) | |
| Sand casting | Min wall 3 mm; draft 1° | [Engineers Edge sand casting guide](https://www.engineersedge.com/sand_cast.htm) (ribs/webs 2.5 mm aluminium, 3.3 mm steel; general walls 6.35 mm over a 127 mm span; draft 2° standard, about 1° minimum) | Our 3 mm matches ribs and webs, and is permissive for large general walls |
| Sheet metal | Thickness 0.5–6 mm | [Protolabs sheet metal guidelines](https://protolabs.com/services/sheet-metal-fabrication/design-guidelines) (0.61–6.35 mm) | Unfolding and bend sequence are not checked |
| Laser cutting | Max plate 20 mm steel, 12 mm non-ferrous | [247TailorSteel laser guidelines](https://247tailorsteel.com/en/submission-guidelines/guidelines-for-laser-cutting) (steel up to 25 mm, stainless 20 mm, aluminium 10 mm) | Our non-ferrous limit (12 mm) is above this supplier's aluminium limit (10 mm) |
| Wire EDM | Height ≤ 300 mm; min wall 0.2 mm | Author's choice | Wire threading not modelled |
| FDM | Min wall 0.8 mm | [Hubs thin-wall guide](https://www.hubs.com/knowledge-base/dfm-tips-for-3d-printed-parts-with-thin-walls/) | |
| SLA | Min wall 0.6 mm | [Hubs thin-wall guide](https://www.hubs.com/knowledge-base/dfm-tips-for-3d-printed-parts-with-thin-walls/) (0.5 supported, 1.0 unsupported) | Between the two |
| LPBF (metal) | Min wall 0.4 mm | [Hubs thin-wall guide](https://www.hubs.com/knowledge-base/dfm-tips-for-3d-printed-parts-with-thin-walls/) (DMLS 0.4–0.8 mm supported) | Lower end |
| FDM, SLA, LPBF | Overhang 45°, support area > 25 / 25 / 15% (soft); build volume 300 / 200 / 300 mm | Overhang angle: common 45° rule (same Hubs guide); area and volume limits are the author's choice | |
| All | Thin region: ≥ 3 samples and ≥ 4 mm² below the limit | Author's choice (added after review) | |

## What needs an expert's review most

The limits marked "author's choice" carry the most uncertainty, especially the undercut, unreachable
area, turning and wire EDM limits. A practising manufacturing engineer should review these before
the verdicts are relied on.
