import sand3d as s3d

CHANNEL_LENGTH = 80.0
CHANNEL_HEIGHT = 20.0
CHANNEL_WIDTH = 15.0
WALL_THICKNESS = 1.5
POCKET_LENGTH = 30.0
POCKET_WIDTH = 10.0
POCKET_DEPTH = 5.0
HOLE_DIAMETER = 3.0
CSK_DIAMETER = 6.0
CSK_ANGLE = 90.0
HOLE_OFFSET_Y = 5.0
CHAMFER_SIZE = 0.5

channel = s3d.extrude("Channel", s3d.rect(CHANNEL_LENGTH, CHANNEL_HEIGHT, chamfer=CHAMFER_SIZE), CHANNEL_WIDTH)
cavity = s3d.extrude("Cavity", s3d.rect(CHANNEL_LENGTH - 2 * WALL_THICKNESS, CHANNEL_HEIGHT - 2 * WALL_THICKNESS, chamfer=CHAMFER_SIZE), CHANNEL_WIDTH + WALL_THICKNESS, on=s3d.Frame((0, 0, WALL_THICKNESS)))
s3d.cut(channel, cavity)
right_end = s3d.Frame((CHANNEL_LENGTH / 2, 0, 0), normal=(1, 0, 0), up=(0, 0, 1))
left_end = s3d.Frame((-CHANNEL_LENGTH / 2, 0, 0), normal=(-1, 0, 0), up=(0, 0, 1))
right_holes = s3d.grid(1, 2, 0, 2 * HOLE_OFFSET_Y, on=right_end)
left_holes = s3d.grid(1, 2, 0, 2 * HOLE_OFFSET_Y, on=left_end)
s3d.hole(channel, HOLE_DIAMETER, on=right_holes, csk=(CSK_DIAMETER, CSK_ANGLE))
s3d.hole(channel, HOLE_DIAMETER, on=left_holes, csk=(CSK_DIAMETER, CSK_ANGLE))