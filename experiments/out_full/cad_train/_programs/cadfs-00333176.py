import sand3d as s3d

EXTRUDE_DEPTH = 5.08

# HEXAGON_PROFILE is the six measured source-sketch vertices, rounded to 0.01 mm.
HEXAGON_PROFILE = [
    (49.81, -86.71),
    (-50.19, -86.49),
    (-100.00, 0.22),
    (-49.81, 86.71),
    (50.19, 86.49),
    (100.00, -0.22),
]

prism = s3d.extrude("HexagonalPrism", s3d.poly(HEXAGON_PROFILE), EXTRUDE_DEPTH)