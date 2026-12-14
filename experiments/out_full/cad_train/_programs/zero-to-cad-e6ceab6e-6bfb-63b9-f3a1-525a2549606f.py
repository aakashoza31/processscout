import sand3d as s3d
OUTER_RADIUS = 30.0
HOUSING_HEIGHT = 40.0
WALL_THICKNESS = 1.2
LATCH_WIDTH = 12.0
LATCH_THICKNESS = 5.0
LATCH_HEIGHT = 15.0
LATCH_OFFSET = 5.0
GROOVE_WIDTH = 10.0
GROOVE_DEPTH = 0.6
GROOVE_CUT = 0.6
CHAMFER_DISTANCE = 0.5
HOLE_DIAMETER = 4.0
HOLE_SPACING = 20.0
housing = s3d.cylinder("housing", 2 * OUTER_RADIUS, HOUSING_HEIGHT)
interior = s3d.at(s3d.cylinder("interior", 2 * (OUTER_RADIUS - WALL_THICKNESS), HOUSING_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
housing = s3d.cut(housing, interior)
s3d.chamfer(housing, CHAMFER_DISTANCE, edges=["top", "bottom"], angle=30)
latch = s3d.at(s3d.box("latch", LATCH_WIDTH, LATCH_THICKNESS, LATCH_HEIGHT), y=LATCH_OFFSET, z=HOUSING_HEIGHT)
housing = s3d.join(housing, latch)
s3d.pocket(housing, s3d.rect(GROOVE_WIDTH, GROOVE_DEPTH), depth=GROOVE_CUT)
s3d.hole(housing, HOLE_DIAMETER, depth=WALL_THICKNESS * 2, on=s3d.grid(1, 2, 0, HOLE_SPACING).move(z=HOUSING_HEIGHT))