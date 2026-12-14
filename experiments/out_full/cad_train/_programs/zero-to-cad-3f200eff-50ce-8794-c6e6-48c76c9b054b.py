import sand3d as s3d

BRACKET_LENGTH = 80
BRACKET_WIDTH = 30
BRACKET_THICKNESS = 10
CHANNEL_WIDTH = 8
CHANNEL_DEPTH = 12
CHAMFER_SIZE = 1
HOLE_DIAMETER = 4
HOLE_DEPTH = 4
HOLE_SPACING = 20
NUM_HOLES = 3
MOUNTING_HOLE_OFFSET = 5

body = s3d.box("Bracket", BRACKET_THICKNESS, BRACKET_WIDTH, BRACKET_LENGTH)
channel = s3d.box("Channel cutter", CHANNEL_WIDTH, CHANNEL_WIDTH + 2, CHANNEL_DEPTH)
channel = s3d.at(channel, y=-BRACKET_WIDTH / 2 + CHANNEL_WIDTH / 2, z=BRACKET_LENGTH / 2 - CHANNEL_DEPTH / 2)
s3d.cut(body, channel)

face = s3d.Frame((0, -BRACKET_WIDTH / 2, BRACKET_LENGTH / 2), normal=(0, -1, 0), up=(0, 0, 1))
hole_frames = s3d.grid(1, NUM_HOLES, 0, HOLE_SPACING, on=face)
s3d.hole(body, HOLE_DIAMETER, depth=HOLE_DEPTH + 1, on=hole_frames)
s3d.chamfer(body, CHAMFER_SIZE, edges="top")