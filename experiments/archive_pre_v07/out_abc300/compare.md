## Census comparison

| | Sand3D (val) | ABC (300) |
|---|---:|---:|
| files run | 1132 | 300 |
| failed to load / timed out | 2 | 0 |
| parts | 1142 | 300 |
| closed (watertight) solids | 96.8% | 86.0% |
| median largest size, mm (10th–90th pct) | 80 (45–167) | 100 (25–655) |
| median thinnest wall, mm | 4.96 | 3.18 |

### Verdict (share of parts)

| | Sand3D (val) | ABC (300) |
|---|---:|---:|
| conventional_as_is | 87.0% | 50.0% |
| after_edits | 11.3% | 44.0% |
| no_route | 0.3% | 2.0% |
| check_units | 1.4% | 4.0% |

### Best process (share of parts)

| | Sand3D (val) | ABC (300) |
|---|---:|---:|
| cnc_milling | 34.9% | 17.7% |
| sheet_metal | 24.6% | 18.7% |
| fdm | 7.7% | 27.0% |
| turning | 12.3% | 11.0% |
| laser_cutting | 15.6% | 6.3% |
| injection_molding | 1.9% | 8.7% |
| sand_casting | 0.8% | 5.0% |
| none | 0.5% | 2.3% |
| sla | 0.8% | 1.3% |
| wire_edm | 0.4% | 1.0% |
| lpbf | 0.4% | 0.7% |
| die_casting | 0.3% | 0.3% |

### Parts with a hard problem of this kind, any process (share of parts)

| | Sand3D (val) | ABC (300) |
|---|---:|---:|
| draft | 95.3% | 91.3% |
| max_wall | 90.8% | 88.7% |
| undercut | 25.0% | 72.0% |
| tool_access | 10.9% | 63.3% |
| min_wall | 29.9% | 42.0% |
| envelope | 7.9% | 24.7% |
| watertight | 3.2% | 14.0% |
| thickness | 5.1% | 6.3% |
| corner_radius | 6.5% | 0.0% |
| wire_access | 1.1% | 5.0% |
| blind_pocket | 3.2% | 0.0% |
| enclosed_void | 0.7% | 0.7% |

Notes
- ABC sample: 300 OBJ meshes picked at random (fixed seed) from the 11,481 in the MAIL-10 obj_cache; list in abc300_list.txt. Run on a 4-core, 4 GB laptop with ProcessScout 0.5.x.
- All 300 finished. 15 meshes over 250,000 triangles were simplified to 250,000 before measuring (noted per part).
- Sand3D column: census with v0.3.0. Later versions change nothing for Sand3D programs (all under 12,000 triangles).
- ABC files are meshes with unknown units (read as mm). Sand3D programs are in mm.
- Detail checks (drill sizes, threads, hole depth, pocket corners) read program numbers, so they run on Sand3D only. Zero for ABC means "not checked", not "no problem".
- Rule-of-thumb limits, no materials declared, no expert check yet.
