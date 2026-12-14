import sand3d as s3d

CHANNEL_WIDTH = 80.0
CHANNEL_HEIGHT = 40.0
FLANGE_THICKNESS = 6.0
WEB_THICKNESS = 4.0
LENGTH = 100.0
SLOT_WIDTH = 12.0
SLOT_HEIGHT = 6.0
BEARING_DIAMETER = 20.0
BEARING_DEPTH = 12.0
BEARING_OFFSET_Z = LENGTH / 2
CHAMFER = 1.0
SIDE_HOLE_DIA = 5.0
SIDE_HOLE_SPACING = 30.0

block = s3d.box("channel", CHANNEL_WIDTH, CHANNEL_HEIGHT, LENGTH)
s3d.hole(block, SLOT_WIDTH, on=s3d.Frame((0, 0, 0)), depth=LENGTH)
# The rectangular opening removes the central region, leaving the back web and side flanges.
opening_width = CHANNEL_WIDTH - 2 * FLANGE_THICKNESS
opening_height = CHANNEL_HEIGHT - WEB_THICKNESS
opening = s3d.at(s3d.box("opening", opening_width, opening_height, LENGTH), x=FLANGE_THICKNESS, z=0)
s3d.cut(block, opening)
s3d.chamfer(block, CHAMFER, edges="all", angle=30)
