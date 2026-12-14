import sand3d as s3d

CIRCLE_RADIUS = 76.2
EXTRUSION_DEPTH = 25.4

# Measured vertices of the source's six-sided sketch, rounded to 0.01 mm.
outline_points = [
    (-43.02, 76.76),
    (44.97, 75.63),
    (87.98, -1.13),
    (43.02, -76.76),
    (-44.97, -75.63),
    (-87.98, 1.13),
]
solid = s3d.extrude("ExtrudedHexagonalSolid", s3d.poly(outline_points), EXTRUSION_DEPTH)