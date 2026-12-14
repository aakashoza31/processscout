import sand3d as s3d
DEPTH = 25.4
# Vertices of the measured outer perimeter of the irregular hexagonal ring, in millimetres.
OUTER = [(-36.66, 34.28), (11.36, 48.89), (48.02, 14.61), (36.66, -34.28), (-11.36, -48.89), (-48.02, -14.61)]
# Vertices of the measured inner perimeter of the irregular hexagonal ring, in millimetres.
INNER = [(-22.27, 19.37), (6.81, 31.00), (31.43, 11.63), (26.96, -19.37), (-2.12, -31.00), (-26.74, -11.63)]
ring = s3d.extrude("HexagonalRing", s3d.poly(OUTER), DEPTH)
opening = s3d.extrude("Opening", s3d.poly(INNER), DEPTH)
s3d.cut(ring, opening)