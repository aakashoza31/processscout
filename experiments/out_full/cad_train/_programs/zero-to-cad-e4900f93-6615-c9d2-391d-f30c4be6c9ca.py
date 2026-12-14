import sand3d as s3d

OVERALL_LENGTH = 80.0
BASE_WIDTH = 30.0
WEB_EXTENSION = 12.0
THICKNESS = 10.0
CHAMFER = 1.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 20.0
SLOT_LENGTH = 40.0
SLOT_HEIGHT = 8.0
SLOT_DEPTH = THICKNESS - 2.0

PROFILE_WIDTH_Y = BASE_WIDTH + WEB_EXTENSION
PROFILE_CENTER_Y = WEB_EXTENSION / 2
body = s3d.box("CaliperBracket", OVERALL_LENGTH, PROFILE_WIDTH_Y, THICKNESS)
s3d.chamfer(body, CHAMFER)
side = s3d.Frame((0, -PROFILE_WIDTH_Y / 2, THICKNESS / 2), normal=(0, -1, 0), up=(0, 0, 1))
s3d.hole(body, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_SPACING, on=side))
slot = s3d.extrude("slot_tool", s3d.rect(SLOT_LENGTH, SLOT_DEPTH), SLOT_HEIGHT)
slot = s3d.at(slot, x=0, y=PROFILE_WIDTH_Y / 2 - SLOT_DEPTH / 2, z=(THICKNESS - SLOT_HEIGHT) / 2)
s3d.cut(body, slot)