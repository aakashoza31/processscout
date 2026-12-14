import sand3d as s3d

OUTER_WIDTH = 60.0
CHANNEL_LENGTH = 80.0
OUTER_HEIGHT = 30.0
WALL_THICKNESS = 1.0
CHAMFER_DISTANCE = 0.5
SCREW_DIAMETER = 3.0
COUNTERSINK_DIAMETER = 6.0
COUNTERSINK_DEPTH = 2.0
HOLE_SPACING = 15.0
HOLE_COUNT = 4

INTERNAL_WIDTH = OUTER_WIDTH - 2 * WALL_THICKNESS
INTERNAL_HEIGHT = OUTER_HEIGHT - WALL_THICKNESS
CAVITY_HEIGHT = OUTER_HEIGHT / 2

body = s3d.box("Channel", OUTER_WIDTH, CHANNEL_LENGTH, OUTER_HEIGHT)
cavity = s3d.box("cavity", INTERNAL_WIDTH, INTERNAL_HEIGHT, CAVITY_HEIGHT)
s3d.cut(body, cavity)
s3d.chamfer(body, CHAMFER_DISTANCE, edges="bottom", angle=30)

left_frame = s3d.Frame((-OUTER_WIDTH / 2, 0, OUTER_HEIGHT / 2), normal=(-1, 0, 0), up=(0, 0, 1))
right_frame = s3d.Frame((OUTER_WIDTH / 2, 0, OUTER_HEIGHT / 2), normal=(1, 0, 0), up=(0, 0, 1))
holes_left = s3d.grid(HOLE_COUNT, 1, HOLE_SPACING, on=left_frame)
holes_right = s3d.grid(HOLE_COUNT, 1, HOLE_SPACING, on=right_frame)
s3d.hole(body, SCREW_DIAMETER, on=holes_left, cbore=(COUNTERSINK_DIAMETER, COUNTERSINK_DEPTH))
s3d.hole(body, SCREW_DIAMETER, on=holes_right, cbore=(COUNTERSINK_DIAMETER, COUNTERSINK_DEPTH))