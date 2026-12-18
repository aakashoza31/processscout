# 4. STEP and mesh files

*About 1 minute.* STEP needs `pip install ".[step]"` (OpenCascade).

```bash
processscout check examples/thin_cup.step --material abs
```

```text
Part thin_cup   material: ABS
  size 50.0 x 50.0 x 30.0 mm   mass 4 g   verdict: makeable after design edits
  makeable now by: none   after edits: Injection molding, CNC milling, FDM
  ...
  [Injection molding] hard: wall 0.40 mm below 0.8 mm
      -> CAD face #10 (plane, 15% of flagged area)
      -> CAD face #4 (plane, 15% of flagged area)
```

A STEP file has no code, so problems point to **CAD faces**: the face number in the file, its
surface type, and the radius for cylinders.

Meshes (STL, OBJ, PLY, GLB) work too, but have no faces to name, so you get the verdict and the
problems without locations:

```bash
processscout check part.stl --units in      # the mesh is in inches
processscout check scene.obj --split        # each separate body is its own part
```

Meshes over 250,000 triangles are simplified before measuring (the report says so). The
exact-detail checks (drills, threads, hole depth, corners) read the program's numbers, so they run
on Sand3D programs only.
