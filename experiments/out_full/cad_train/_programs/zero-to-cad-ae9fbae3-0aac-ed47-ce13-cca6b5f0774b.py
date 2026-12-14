import sand3d as s3d

CHANNEL_LENGTH = 80.0
CHANNEL_WIDTH = 40.0
CHANNEL_HEIGHT = 30.0
WALL_THICKNESS = 3.0
RIB_THICKNESS = 2.0
HOLE_DIAMETER = 4.0
HOLE_SPACING_X = 15.0
HOLE_SPACING_Y = 10.0
NUM_HOLES_X = 3
NUM_HOLES_Y = 2
CHAMFER_SIZE = 0.8

inner_width = CHANNEL_WIDTH - 2 * WALL_THICKNESS
inner_height = CHANNEL_HEIGHT - 2 * WALL_THICKNESS
inner_length = CHANNEL_LENGTH + 2 * WALL_THICKNESS
channel = s3d.box("channel", CHANNEL_WIDTH, CHANNEL_LENGTH, CHANNEL_HEIGHT)
inner = s3d.at(s3d.box("inner cut", inner_width, inner_length, inner_height), z=WALL_THICKNESS)
s3d.cut(channel, inner)
rib = s3d.at(s3d.box("rib", inner_width, CHANNEL_LENGTH, RIB_THICKNESS), z=CHANNEL_HEIGHT)
s3d.join(channel, rib)
