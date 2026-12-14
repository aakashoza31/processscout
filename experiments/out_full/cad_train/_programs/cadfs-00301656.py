import sand3d as s3d

BASE_DEPTH = 5.0
ADDED_DEPTH = 5.0
TOTAL_DEPTH = BASE_DEPTH + ADDED_DEPTH

# Rounded XY sketch vertices of the source hexagonal outline, in millimetres.
hexagon_points = [
    (-37.47, 21.70),
    (0.05, 43.30),
    (37.53, 21.61),
    (37.47, -21.70),
    (-0.05, -43.30),
    (-37.53, -21.61),
]
outline = s3d.poly(hexagon_points)
solid = s3d.extrude("hexagonal_solid", outline, TOTAL_DEPTH)