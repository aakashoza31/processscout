import sand3d as s3d
import math

CHANNEL_WIDTH = 70.0
CHANNEL_HEIGHT = 30.0
CHANNEL_THICKNESS = 5.0
CHANNEL_LENGTH = 100.0
HOLE_DIAMETER = 6.0
HOLE_SPACING = 20.0
HOLE_MARGIN = 2.0
CHAMFER_DISTANCE = 1.0

side_height = CHANNEL_HEIGHT - CHANNEL_THICKNESS
top_width = CHANNEL_WIDTH - CHANNEL_THICKNESS
hole_count = max(1, int(math.floor((CHANNEL_LENGTH - 2 * HOLE_MARGIN) / HOLE_SPACING)))
bottom = s3d.at(s3d.box("Channel", CHANNEL_WIDTH, CHANNEL_THICKNESS, CHANNEL_LENGTH), y=-13.75)
left_side = s3d.at(s3d.box("Left side", CHANNEL_THICKNESS, side_height, CHANNEL_LENGTH), x=-CHANNEL_WIDTH / 2 + CHANNEL_THICKNESS / 2, y=1.25)
top = s3d.at(s3d.box("Top", top_width, CHANNEL_THICKNESS, CHANNEL_LENGTH), x=-CHANNEL_THICKNESS / 2, y=13.75)
channel = s3d.join(bottom, left_side, top)
s3d.chamfer(channel, CHAMFER_DISTANCE)
s3d.hole(channel, HOLE_DIAMETER, on=s3d.Frame((0, -13.75, 12), normal=(1, 0, 0)))
s3d.hole(channel, HOLE_DIAMETER, on=s3d.Frame((0, -13.75, 32), normal=(1, 0, 0)))