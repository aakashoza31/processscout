import sand3d as s3d

BRACKET_WIDTH = 80.0
BRACKET_DEPTH = 30.0
BRACKET_THICKNESS = 8.0
RIB_HEIGHT = 3.0
RIB_WIDTH = 6.0
RIB_SPACING = 12.0
RIB_MARGIN = 6.0
RIB_THICKNESS = 2.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 12.0
SLOT_SPACING = 20.0
SLOT_COUNT = 3
CHAMFER_SIZE = 0.8

base = s3d.at(s3d.extrude("WiperMotorBracket", s3d.rect(BRACKET_WIDTH, BRACKET_DEPTH, chamfer=CHAMFER_SIZE), BRACKET_THICKNESS), y=-RIB_HEIGHT / 4)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS), y=BRACKET_DEPTH / 2 - RIB_HEIGHT / 4, z=0)
ribs = s3d.at(ribs, on=s3d.grid(6, 1, RIB_SPACING, 0).move(x=-BRACKET_WIDTH / 2 + RIB_MARGIN + 2.5 * RIB_SPACING))
s3d.join(base, ribs)
slots = s3d.at(s3d.box("slot cutter", SLOT_WIDTH, BRACKET_THICKNESS + 1.0, SLOT_LENGTH), y=BRACKET_DEPTH / 2 + RIB_HEIGHT / 2 - (BRACKET_THICKNESS + 1.0) / 2 - RIB_HEIGHT / 4, z=RIB_THICKNESS / 2)
slots = s3d.at(slots, on=s3d.grid(SLOT_COUNT, 1, SLOT_SPACING, 0))
s3d.cut(base, slots)