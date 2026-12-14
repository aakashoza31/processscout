import sand3d as s3d

SIDE = 38.10
WALL = 3.175
LENGTH = 247.65
HOLE_DIAMETER = 14.2875
EDGE_RADIUS = 3.175
TRIANGLE_RISE = 19.05

INNER_SIDE = SIDE - 2 * WALL
HALF_SIDE = SIDE / 2
HALF_LENGTH = LENGTH / 2
TRIANGLE_END = -HALF_LENGTH
TRIANGLE_UPPER = TRIANGLE_END + TRIANGLE_RISE

# Build the outside profile as a rounded square tube section and extrude along Z.
tube = s3d.extrude("SquareTube", s3d.rect(SIDE, SIDE, r=EDGE_RADIUS), LENGTH)
tube = s3d.at(tube, z=-HALF_LENGTH)
inner = s3d.extrude("InnerCavity", s3d.rect(INNER_SIDE, INNER_SIDE), LENGTH + WALL)
inner = s3d.at(inner, z=-HALF_LENGTH - WALL / 2)
s3d.cut(tube, inner)

# Three transverse holes through both walls.
forbidden = None
