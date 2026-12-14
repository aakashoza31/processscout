import sand3d as s3d

CHANNEL_LENGTH = 80.0
OVERALL_WIDTH = 60.0
OVERALL_HEIGHT = 40.0
WALL_THICKNESS = 2.0
TAB_WIDTH = 15.0
TAB_HEIGHT = 10.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 20.0
CHAMFER_SIZE = 0.5

channel = s3d.extrude("channel", s3d.poly([(-22.5, 0), (-37.5, 0), (-37.5, 10), (-22.5, 10), (-22.5, 40), (37.5, 40), (37.5, 2), (-20.5, 2), (-20.5, 0)]), CHANNEL_LENGTH)
channel = s3d.transform(channel, rx=90, y=40)
s3d.chamfer(channel, CHAMFER_SIZE, angle=30)
side = s3d.Frame((37.5, 0, 20), normal=(1, 0, 0), up=(0, 0, 1))
s3d.hole(channel, HOLE_DIAMETER, depth=WALL_THICKNESS + 4, on=s3d.grid(4, 1, HOLE_SPACING, on=side))
