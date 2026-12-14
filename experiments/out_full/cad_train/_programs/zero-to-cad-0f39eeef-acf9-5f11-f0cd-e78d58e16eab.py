import sand3d as s3d

BODY_WIDTH = 50.0
BODY_LENGTH = 70.0
BODY_THICKNESS = 15.0
OUTER_DIAMETER = 30.0
INNER_DIAMETER = 20.0
WALL_THICKNESS = (OUTER_DIAMETER - INNER_DIAMETER) / 2.0
GROOVE_WIDTH = 10.0
GROOVE_LENGTH = 60.0
GROOVE_DEPTH = 2.0
HOLE_DIAMETER = 4.0
HOLE_ROWS = 3
HOLE_COLS = 5
HOLE_PITCH_X = 12.0
HOLE_PITCH_Y = 12.0
CHAMFER_DIST = 0.8

housing = s3d.box("housing", BODY_WIDTH, BODY_LENGTH, BODY_THICKNESS)
boss = s3d.cylinder("boss", OUTER_DIAMETER, BODY_THICKNESS)
s3d.join(housing, boss)
s3d.hole(housing, INNER_DIAMETER)
s3d.pocket(housing, s3d.rect(GROOVE_WIDTH, GROOVE_LENGTH), depth=GROOVE_DEPTH, on=housing.face("top"))
front = s3d.Frame((0, BODY_LENGTH / 2, BODY_THICKNESS / 2), normal=(0, 1, 0))
s3d.hole(housing, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_PITCH_X, HOLE_PITCH_Y, on=front))
s3d.chamfer(housing, CHAMFER_DIST, edges="side")