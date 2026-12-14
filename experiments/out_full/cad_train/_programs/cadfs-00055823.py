import sand3d as s3d

SIDE_LENGTH = 127.0
DEPTH = 76.2
WALL_THICKNESS = 6.35
FILLET_RADIUS = 12.7
HOLE_DIAMETER = 6.35

# Source hole centres recentered about the XY box centre, in millimetres.
HOLE_POSITIONS = [
    (-11.24, -9.10),
    (5.27, 12.15),
    (24.50, -9.99),
]

outer = s3d.box("OuterSolid", SIDE_LENGTH, SIDE_LENGTH, DEPTH)
inner = s3d.at(s3d.box("Cavity", SIDE_LENGTH, SIDE_LENGTH - 2 * WALL_THICKNESS, DEPTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(outer, inner)
s3d.hole(outer, HOLE_DIAMETER, on=HOLE_POSITIONS)