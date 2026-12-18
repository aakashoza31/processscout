## Dataset runs, ProcessScout v0.7.0

| | CAD (validation) | CAD (train) | AutoMate parts | AutoMate assemblies | ABC sample | Sand3D CAD | Sand3D AutoMate |
|---|---:|---:|---:|---:|---:|---:|---:|
| programs / files | 1,132 | 23,363 | 2,297 | 872 | 300 | 24,495 | 3,169 |
| failed to build or load | 2 | 8 | 0 | 0 | 0 | 10 | 0 |
| parts | 1,142 | 23,655 | 2,325 | 4,863 | 300 | 24,797 | 7,188 |
| closed solids | 96.8% | 96.5% | 95.7% | 97.6% | 86.0% | 96.5% | 97.0% |
| median largest size (mm) | 80 | 80 | 91 | 101 | 100 | 80 | 100 |
| makeable now by some process | 94.7% | 93.4% | 89.2% | 91.4% | 77.3% | 93.4% | 90.7% |
| makeable now by a conventional process | 85.5% | 84.4% | 80.6% | 86.3% | 50.3% | 84.4% | 84.5% |
| mold-locking undercut (>1% of area) | 19.8% | 20.4% | 26.3% | 17.6% | 63.0% | 20.4% | 20.5% |
| unreachable faces (>2% of area) | 6.8% | 10.1% | 7.3% | 6.8% | 49.3% | 10.0% | 6.9% |
| min-wall finding on some process | 56.0% | 52.1% | 56.8% | 41.3% | 58.7% | 52.2% | 46.3% |
| violations traced to a code line | 89.4% | 88.0% | 80.9% | 72.4% | 0.0% | 88.1% | 75.3% |

### Verdict (share of parts)

| | CAD (validation) | CAD (train) | AutoMate parts | AutoMate assemblies | ABC sample | Sand3D CAD | Sand3D AutoMate |
|---|---:|---:|---:|---:|---:|---:|---:|
| makeable as-is (conventional) | 84.6% | 83.4% | 78.7% | 81.9% | 48.3% | 83.4% | 80.9% |
| printable now, conventional after edits | 9.2% | 9.0% | 8.6% | 5.1% | 27.0% | 9.0% | 6.2% |
| after edits | 4.6% | 5.5% | 8.7% | 6.9% | 18.7% | 5.5% | 7.5% |
| check units | 1.4% | 1.6% | 3.3% | 5.8% | 4.0% | 1.6% | 5.0% |
| no route | 0.3% | 0.4% | 0.7% | 0.3% | 2.0% | 0.4% | 0.5% |

### Best process (share of parts)

| | CAD (validation) | CAD (train) | AutoMate parts | AutoMate assemblies | ABC sample | Sand3D CAD | Sand3D AutoMate |
|---|---:|---:|---:|---:|---:|---:|---:|
| cnc_milling | 32.8% | 32.3% | 29.5% | 21.9% | 18.3% | 32.3% | 24.3% |
| sheet_metal | 25.1% | 24.1% | 15.8% | 9.6% | 18.3% | 24.1% | 11.6% |
| laser_cutting | 15.4% | 12.1% | 20.3% | 24.4% | 6.3% | 12.3% | 23.1% |
| turning | 11.7% | 15.6% | 12.4% | 25.4% | 10.7% | 15.4% | 21.2% |
| fdm | 6.7% | 8.4% | 8.6% | 6.1% | 23.7% | 8.3% | 6.9% |
| injection_molding | 2.2% | 2.2% | 4.0% | 4.2% | 9.3% | 2.2% | 4.1% |
| sand_casting | 0.7% | 1.4% | 3.5% | 5.3% | 4.7% | 1.4% | 4.7% |
| sla | 1.3% | 1.0% | 1.7% | 0.9% | 2.7% | 1.0% | 1.2% |
| wire_edm | 1.1% | 0.7% | 0.7% | 0.6% | 1.0% | 0.8% | 0.7% |
| lpbf | 2.0% | 1.4% | 1.7% | 0.8% | 2.3% | 1.4% | 1.1% |
| die_casting | 0.3% | 0.2% | 0.7% | 0.4% | 0.3% | 0.2% | 0.5% |
| none | 0.5% | 0.6% | 1.0% | 0.6% | 2.3% | 0.6% | 0.7% |

### Exact-detail findings (parts with the finding on any process)

| | CAD (validation) | CAD (train) | AutoMate parts | AutoMate assemblies | ABC sample | Sand3D CAD | Sand3D AutoMate |
|---|---:|---:|---:|---:|---:|---:|---:|
| sharp or deep pocket corner | 75 | 1,730 | 74 | 97 | 0 | 1,805 | 171 |
| non-stock drill size | 49 | 830 | 388 | 552 | 0 | 879 | 940 |
| deep blind hole | 57 | 1,131 | 70 | 79 | 0 | 1,188 | 149 |
| non-ISO thread | 0 | 0 | 8 | 13 | 0 | 0 | 21 |
| blind pocket (wire EDM) | 36 | 498 | 16 | 15 | 0 | 534 | 31 |

Build failures by error type: CAD (validation): {'ValueError': 2}; CAD (train): {'ValueError': 8}; AutoMate parts: {}; AutoMate assemblies: {}; ABC sample: {}; Sand3D CAD: {'ValueError': 10}; Sand3D AutoMate: {}
