import sand3d as s3d

EXTRUSION_DEPTH = 2.4

# Measured XY outline vertices of the six-sided sketch, rounded to 0.01 mm.
PROFILE_POINTS = [(3.17, -0.06), (1.53, -2.78), (-1.64, -2.72), (-3.17, 0.06), (-1.53, 2.78), (1.64, 2.72)]

solid = s3d.extrude("ExtrudedHexagonalSolid", s3d.poly(PROFILE_POINTS), EXTRUSION_DEPTH)