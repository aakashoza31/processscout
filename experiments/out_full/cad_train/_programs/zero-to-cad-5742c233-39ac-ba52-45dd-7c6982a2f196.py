import sand3d as s3d
LENGTH = 80.0
WIDTH = 40.0
THICKNESS = 10.0
CHANNEL_WIDTH = 8.0
CHANNEL_HEIGHT = 5.0
CHANNEL_FILLET_RADIUS = 1.0
POCKET_WIDTH = 12.0
POCKET_DEPTH = 6.0
POCKET_LENGTH = 20.0
POCKET_CHAMFER = 0.8
HOLE_DIAMETER = 3.0
HOLE_SPACING_X = 15.0
HOLE_SPACING_Y = 10.0
HOLE_ROWS = 2
HOLE_COLS = 3
part = s3d.box("Part", LENGTH, WIDTH, THICKNESS)
channel_profile = s3d.rect(LENGTH * 1.1, CHANNEL_WIDTH, r=CHANNEL_FILLET_RADIUS)
channel = s3d.extrude("Channel cutter", channel_profile, CHANNEL_HEIGHT)
channel = s3d.at(channel, z=THICKNESS / 2)
s3d.cut(part, channel)
pocket_profile = s3d.rect(POCKET_LENGTH, POCKET_WIDTH, chamfer=POCKET_CHAMFER)
pocket = s3d.extrude("Pocket cutter", pocket_profile, POCKET_DEPTH)
pocket = s3d.at(pocket, y=CHANNEL_WIDTH / 2 + POCKET_WIDTH / 2, z=THICKNESS - POCKET_DEPTH)
s3d.cut(part, pocket)
s3d.hole(part, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y))