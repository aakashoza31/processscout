import sand3d as s3d

OUTER_WIDTH = 40.0
OUTER_HEIGHT = 40.0
CHANNEL_LENGTH = 80.0
WALL_THICKNESS = 2.0
LIP_LENGTH = 20.0
LIP_DEPTH = 2.0
CHAMFER_DIST = 0.5
HOLE_DIAMETER = 4.0
HOLE_SPACING = 15.0
HOLE_COUNT = 4

body = s3d.box("Channel", OUTER_WIDTH, CHANNEL_LENGTH, OUTER_HEIGHT)
cavity = s3d.at(s3d.box("cavity", OUTER_WIDTH - 2 * WALL_THICKNESS, CHANNEL_LENGTH - 2 * WALL_THICKNESS, OUTER_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
hole_frames = [s3d.Frame((OUTER_WIDTH / 2, OUTER_HEIGHT / 2 + (index - (HOLE_COUNT - 1) / 2) * HOLE_SPACING, OUTER_HEIGHT / 2), normal=(1, 0, 0)) for index in range(HOLE_COUNT)]
s3d.hole(body, HOLE_DIAMETER, on=hole_frames)
s3d.chamfer(body, CHAMFER_DIST, edges="all", angle=30)