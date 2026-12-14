import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 60.0
BLOCK_HEIGHT = 20.0
CHANNEL_WIDTH = 12.0
CHANNEL_HEIGHT = 10.0
CHANNEL_OFFSET = 5.0
VENT_WIDTH = 8.0
VENT_LENGTH = BLOCK_LENGTH - 20.0
VENT_DEPTH = 3.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 30.0
CHANNEL_CIRCLE_RADIUS = 4.0

part = s3d.box("Part", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
hole_frames = [s3d.Frame((0, -HOLE_SPACING / 2, BLOCK_HEIGHT / 2), normal=(1, 0, 0)), s3d.Frame((0, HOLE_SPACING / 2, BLOCK_HEIGHT / 2), normal=(1, 0, 0))]
s3d.hole(part, HOLE_DIAMETER, depth=BLOCK_LENGTH, on=hole_frames)
vent = s3d.at(s3d.box("Vent tool", VENT_LENGTH, VENT_WIDTH, VENT_DEPTH + 2), z=BLOCK_HEIGHT - VENT_DEPTH - 2)
s3d.cut(part, vent)
channel_a = s3d.at(s3d.box("Channel tool", CHANNEL_WIDTH, CHANNEL_HEIGHT, BLOCK_HEIGHT + 2), y=-BLOCK_WIDTH / 2 + CHANNEL_OFFSET + CHANNEL_WIDTH / 2, z=BLOCK_HEIGHT / 2)
island_a = s3d.at(s3d.cylinder("Island tool", CHANNEL_CIRCLE_RADIUS * 2, BLOCK_HEIGHT + 2), y=-BLOCK_WIDTH / 2 + CHANNEL_OFFSET + CHANNEL_WIDTH / 2, z=BLOCK_HEIGHT / 2)
s3d.cut(channel_a, island_a)
s3d.cut(part, channel_a)
channel_b = s3d.at(s3d.box("Channel tool", CHANNEL_HEIGHT, CHANNEL_WIDTH, BLOCK_HEIGHT + 2), y=BLOCK_WIDTH / 2 - CHANNEL_OFFSET - CHANNEL_WIDTH / 2, z=BLOCK_HEIGHT / 2)
island_b = s3d.at(s3d.cylinder("Island tool", CHANNEL_CIRCLE_RADIUS * 2, BLOCK_HEIGHT + 2), y=BLOCK_WIDTH / 2 - CHANNEL_OFFSET - CHANNEL_WIDTH / 2, z=BLOCK_HEIGHT / 2)
s3d.cut(channel_b, island_b)
s3d.cut(part, channel_b)