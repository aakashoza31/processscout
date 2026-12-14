## Census comparison

| | Sand3D (val) | ABC (300) |
|---|---:|---:|
| files run | 1132 | 300 |
| failed to load / timed out | 2 | 8 |
| parts | 1142 | 292 |
| closed (watertight) solids | 96.8% | 88.0% |
| median largest size, mm (10th–90th pct) | 80 (45–167) | 100 (25–649) |
| median thinnest wall, mm | 4.96 | 3.17 |

### Verdict (share of parts)

| | Sand3D (val) | ABC (300) |
|---|---:|---:|
| conventional_as_is | 87.0% | 50.7% |
| after_edits | 11.3% | 43.5% |
| no_route | 0.3% | 1.7% |
| check_units | 1.4% | 4.1% |

### Best process (share of parts)

| | Sand3D (val) | ABC (300) |
|---|---:|---:|
| cnc_milling | 34.9% | 17.8% |
| sheet_metal | 24.6% | 18.8% |
| fdm | 7.7% | 28.1% |
| turning | 12.3% | 10.6% |
| laser_cutting | 15.6% | 6.5% |
| injection_molding | 1.9% | 8.2% |
| sand_casting | 0.8% | 4.8% |
| none | 0.5% | 2.1% |
| sla | 0.8% | 1.4% |
| wire_edm | 0.4% | 1.0% |
| lpbf | 0.4% | 0.7% |
| die_casting | 0.3% | 0.0% |

### Parts with a hard problem of this kind, any process (share of parts)

| | Sand3D (val) | ABC (300) |
|---|---:|---:|
| draft | 95.3% | 91.4% |
| max_wall | 90.8% | 88.7% |
| undercut | 25.0% | 71.9% |
| tool_access | 10.9% | 63.0% |
| min_wall | 29.9% | 42.5% |
| envelope | 7.9% | 24.0% |
| watertight | 3.2% | 12.0% |
| thickness | 5.1% | 6.5% |
| corner_radius | 6.5% | 0.0% |
| wire_access | 1.1% | 5.1% |
| blind_pocket | 3.2% | 0.0% |
| enclosed_void | 0.7% | 0.7% |

Notes
- ABC sample: 300 OBJ meshes picked at random (fixed seed) from the 11,481 in the MAIL-10 obj_cache; list in abc300_list.txt.
- 8 ABC files did not finish: out of memory on a 4 GB laptop (large meshes, up to ~300 MB). Not counted as parts.
- ABC files are meshes with unknown units (read as mm). Sand3D programs are in mm.
- Detail checks (drill sizes, threads, hole depth, pocket corners) read program numbers, so they run on Sand3D only. Zero for ABC means "not checked", not "no problem".
- Rule-of-thumb limits, no materials declared, no expert check yet.
