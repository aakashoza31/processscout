import sand3d as s3d

CHANNEL_WIDTH = 100.0
CHANNEL_HEIGHT = 56.0
FLANGE_THICKNESS = 3.0
WEB_THICKNESS = 3.0
CHANNEL_LENGTH = 100.0
HOLE_DIAMETER = 13.2
HOLE_COUNT = 2
HOLE_SPACING = 50.0

channel = s3d.extrude("Channel", s3d.poly([
    (50, -28), (50, 28), (-50, 28), (-50, 25), (47, 25),
    (47, -25), (-50, -25), (-50, -28),
]), CHANNEL_LENGTH)
s3d.hole(channel, HOLE_DIAMETER, on=s3d.grid(1, HOLE_COUNT, 0, HOLE_SPACING, on=s3d.Frame((0, 0, 50), normal=(0, 1, 0), up=(0, 0, 1))))