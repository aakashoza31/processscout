import sand3d as s3d

CHANNEL_LENGTH = 80.0
OUTER_HEIGHT = 40.0
OUTER_WIDTH = 30.0
WEB_THICKNESS = 4.0
FLANGE_THICKNESS = 6.0
GROOVE_WIDTH = 12.0
GROOVE_LENGTH = 50.0
GROOVE_DEPTH = 3.0
HOLE_DIAMETER = 6.0
HOLE_OFFSET_FROM_START = 20.0
CHAMFER = 1.5

channel = s3d.extrude("Channel", [(-3, -20), (-3, 20), (3, 20), (3, 14), (1, 14), (1, -14), (3, -14), (3, -20)], CHANNEL_LENGTH)
s3d.chamfer(channel, CHAMFER, edges="bottom")
s3d.hole(channel, HOLE_DIAMETER, on=s3d.Frame((0, 0, HOLE_OFFSET_FROM_START), normal=(1, 0, 0), up=(0, 0, 1)))
groove = s3d.at(s3d.box("groove cutter", GROOVE_WIDTH, GROOVE_DEPTH + FLANGE_THICKNESS, GROOVE_LENGTH), y=OUTER_HEIGHT / 2 - GROOVE_DEPTH / 2, z=(GROOVE_LENGTH - CHANNEL_LENGTH) / 2)
s3d.cut(channel, groove)