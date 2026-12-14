import sand3d as s3d
OUTER_LENGTH = 80.0
OUTER_WIDTH = 50.0
OUTER_HEIGHT = 20.0
WALL_THICKNESS = 2.0
RIB_THICKNESS = 6.0
RIB_HEIGHT = 12.0
CHAMFER_SIZE = 1.0
BLIND_HOLE_DIAMETER = 3.0
BLIND_HOLE_DEPTH = 8.0
BLIND_HOLE_ROWS = 2
BLIND_HOLE_COLS = 3
BLIND_HOLE_SPACING_X = 20.0
BLIND_HOLE_SPACING_Y = 15.0
VENT_WIDTH = 30.0
VENT_HEIGHT = 8.0

base = s3d.box("Part", OUTER_LENGTH, OUTER_WIDTH, OUTER_HEIGHT)
cavity_height = OUTER_HEIGHT - 2 * WALL_THICKNESS
cavity = s3d.at(s3d.box("Cavity", OUTER_LENGTH - 2 * WALL_THICKNESS, OUTER_WIDTH - 2 * WALL_THICKNESS, cavity_height), z=WALL_THICKNESS)
s3d.cut(base, cavity)
rib = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_THICKNESS, RIB_HEIGHT), z=WALL_THICKNESS)
s3d.join(base, rib)
# Clip the two front (+Y) vertical corners with triangular prisms.
right_cut = s3d.at(s3d.extrude("Right corner chamfer", s3d.poly([(OUTER_LENGTH / 2, OUTER_WIDTH / 2 - CHAMFER_SIZE), (OUTER_LENGTH / 2, OUTER_WIDTH / 2), (OUTER_LENGTH / 2 - CHAMFER_SIZE, OUTER_WIDTH / 2)]), OUTER_HEIGHT + 2 * WALL_THICKNESS), z=-WALL_THICKNESS)
left_cut = s3d.at(s3d.extrude("Left corner chamfer", s3d.poly([(-OUTER_LENGTH / 2, OUTER_WIDTH / 2), (-OUTER_LENGTH / 2, OUTER_WIDTH / 2 - CHAMFER_SIZE), (-OUTER_LENGTH / 2 + CHAMFER_SIZE, OUTER_WIDTH / 2)]), OUTER_HEIGHT + 2 * WALL_THICKNESS), z=-WALL_THICKNESS)
s3d.cut(base, right_cut, left_cut)
vent_depth = OUTER_HEIGHT - WALL_THICKNESS
vent = s3d.at(s3d.box("Vent cutter", VENT_WIDTH, vent_depth, VENT_HEIGHT), y=-OUTER_WIDTH / 2 + vent_depth / 2, z=OUTER_HEIGHT / 2)
s3d.cut(base, vent)
s3d.hole(base, BLIND_HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH, on=s3d.grid(BLIND_HOLE_COLS, BLIND_HOLE_ROWS, BLIND_HOLE_SPACING_X, BLIND_HOLE_SPACING_Y).move(z=OUTER_HEIGHT))