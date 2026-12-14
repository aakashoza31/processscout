import sand3d as s3d

BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 40.0
BRACKET_THICKNESS = 6.0
SLOT_WIDTH = 20.0
SLOT_HEIGHT = 30.0
HOLE_DIAMETER = 6.0
HOLE_SPACING = 50.0
RIB_HEIGHT = 4.0
RIB_THICKNESS = 3.0
RIB_SPACING = 15.0
RIB_COUNT = 4

rib_step = (BRACKET_LENGTH - 2 * RIB_SPACING) / (RIB_COUNT - 1)
rib_end = BRACKET_LENGTH / 2 - RIB_SPACING
plate = s3d.at(s3d.box("Bracket", BRACKET_WIDTH, BRACKET_LENGTH, BRACKET_THICKNESS), z=RIB_HEIGHT)
notch = s3d.at(s3d.box("slot cutter", SLOT_WIDTH, BRACKET_THICKNESS + 1.0, BRACKET_THICKNESS), y=-BRACKET_LENGTH / 2 + (BRACKET_THICKNESS + 1.0) / 2, z=RIB_HEIGHT)
s3d.cut(plate, notch)

def rib(y):
    return s3d.at(s3d.box("rib", RIB_THICKNESS, BRACKET_WIDTH - 4, RIB_HEIGHT), y=y, z=0)

s3d.join(plate, rib(-rib_end), rib(-rib_end + rib_step), rib(-rib_end + 2 * rib_step), rib(rib_end))