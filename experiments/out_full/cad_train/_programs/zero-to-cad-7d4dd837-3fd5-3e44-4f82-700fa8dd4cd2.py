import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_HEIGHT = 40.0
WALL_THICKNESS = 4.0
LENGTH = 100.0
HOLE_DIAMETER = 5.0
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 15.0
HOLE_DEPTH = 30.0
CHAMFER = 1.0

INNER_WIDTH = OUTER_WIDTH - 2 * WALL_THICKNESS
INNER_HEIGHT = OUTER_HEIGHT - 2 * WALL_THICKNESS
CAVITY_LENGTH = LENGTH - 2 * WALL_THICKNESS

outer = s3d.extrude("Enclosure", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT, chamfer=CHAMFER), LENGTH)
cavity = s3d.at(s3d.extrude("Cavity", s3d.rect(INNER_WIDTH, INNER_HEIGHT, chamfer=CHAMFER), CAVITY_LENGTH), z=WALL_THICKNESS)
s3d.cut(outer, cavity)

right_side = s3d.Frame((OUTER_WIDTH / 2, 3, LENGTH / 2), (-1, 0, 0), (0, 0, 1))
left_side = s3d.Frame((-OUTER_WIDTH / 2, 3, LENGTH / 2), (1, 0, 0), (0, 0, 1))
s3d.hole(outer, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(2, 5, HOLE_SPACING_Y, HOLE_SPACING_X, on=right_side))
s3d.hole(outer, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(2, 5, HOLE_SPACING_Y, HOLE_SPACING_X, on=left_side))