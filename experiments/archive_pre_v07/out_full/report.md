## Full Sand3D run

| | CAD (validation) | CAD (train) | AutoMate parts | AutoMate assemblies |
|---|---:|---:|---:|---:|
| programs | 1,132 | 23,363 | 2,297 | 872 |
| failed to build | 2 | 8 | 0 | 0 |
| parts | 1,142 | 23,655 | 2,325 | 4,863 |
| closed solids | 96.8% | 96.5% | 95.7% | 97.6% |
| median largest size (mm) | 80 | 80 | 91 | 101 |
| problems traced to a code line | 88.7% | 87.4% | 80.3% | 71.7% |

### Verdict (share of parts)

| | CAD (validation) | CAD (train) | AutoMate parts | AutoMate assemblies |
|---|---:|---:|---:|---:|
| makeable as-is | 87.0% | 85.7% | 82.3% | 83.9% |
| after edits | 11.3% | 12.3% | 13.7% | 10.0% |
| check units | 1.4% | 1.6% | 3.3% | 5.8% |
| no route | 0.3% | 0.4% | 0.7% | 0.3% |

### Best process (share of parts)

| | CAD (validation) | CAD (train) | AutoMate parts | AutoMate assemblies |
|---|---:|---:|---:|---:|
| cnc_milling | 34.9% | 33.4% | 31.1% | 22.5% |
| sheet_metal | 24.6% | 24.1% | 15.9% | 9.7% |
| laser_cutting | 15.6% | 12.1% | 20.3% | 24.4% |
| turning | 12.3% | 16.2% | 13.2% | 25.8% |
| fdm | 7.7% | 8.9% | 8.6% | 6.1% |
| injection_molding | 1.9% | 2.0% | 3.5% | 3.8% |
| sand_casting | 0.8% | 1.4% | 3.6% | 5.5% |
| sla | 0.8% | 0.3% | 0.7% | 0.3% |
| wire_edm | 0.4% | 0.3% | 0.4% | 0.5% |
| lpbf | 0.4% | 0.4% | 1.0% | 0.5% |
| die_casting | 0.3% | 0.2% | 0.6% | 0.3% |
| none | 0.5% | 0.6% | 1.0% | 0.6% |

### Exact-detail findings (parts)

| | CAD (validation) | CAD (train) | AutoMate parts | AutoMate assemblies |
|---|---:|---:|---:|---:|
| sharp or deep pocket corner | 75 | 1,730 | 74 | 97 |
| non-stock drill size | 49 | 830 | 388 | 552 |
| deep blind hole | 57 | 1,131 | 70 | 79 |
| non-ISO thread | 0 | 0 | 8 | 13 |
| blind pocket (wire EDM) | 36 | 498 | 16 | 15 |

Build failures by error type: CAD (validation): {'ValueError': 2}; CAD (train): {'ValueError': 8}; AutoMate parts: {}; AutoMate assemblies: {}
