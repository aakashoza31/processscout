import sand3d as s3d

DEPTH = 4.0
HOLE_RADIUS = 1.5

# Rounded-to-0.01 measured XY vertices of the slightly rotated hexagonal outline.
HEXAGON_VERTICES = [
    (4.43, -0.05),
    (2.17, -3.86),
    (-2.26, -3.81),
    (-4.43, 0.05),
    (-2.17, 3.86),
    (2.26, 3.81),
]
body = s3d.extrude("Hexagonal prism with hole", s3d.poly(HEXAGON_VERTICES), DEPTH)
s3d.hole(body, 2 * HOLE_RADIUS)