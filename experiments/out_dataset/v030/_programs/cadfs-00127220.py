import sand3d as s3d

INNER_RADIUS = 25.4
OUTER_RADIUS = 31.75
TUBE_HEIGHT = 279.4
CUT_DEPTH = 25.4

# Fitted cut-sketch endpoint, corner and tangent coordinates, rounded to 0.01 mm.
CUT_SKETCH = [
    (0.00, 298.29),
    (-57.35, 12.28),
    (-57.35, 299.44),
    (0.00, -370.25),
    (-159.43, -197.85),
]

tube = s3d.tube("Tube", OUTER_RADIUS * 2, INNER_RADIUS * 2, TUBE_HEIGHT)
profile = s3d.poly([
    s3d.spline(CUT_SKETCH[:2], tangents=(CUT_SKETCH[3], CUT_SKETCH[4])),
    CUT_SKETCH[1], CUT_SKETCH[2], CUT_SKETCH[0],
])
cutter = s3d.extrude("CutProfile", profile, CUT_DEPTH, both=True)
cutter = s3d.at(cutter, rx=90)
s3d.cut(tube, cutter)