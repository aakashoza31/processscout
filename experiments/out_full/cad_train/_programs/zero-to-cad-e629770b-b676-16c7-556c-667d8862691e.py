import sand3d as s3d

BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 40.0
BRACKET_THICKNESS = 8.0
RIB_WIDTH = 12.0
RIB_HEIGHT = 20.0
KEYWAY_WIDTH = 6.0
KEYWAY_DEPTH = 4.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 30.0
SLOT_DEPTH = BRACKET_THICKNESS - 2.0
SLOT_COUNT = 3
SLOT_SPACING = 12.0
CHAMFER_SIZE = 1.0

base = s3d.box("Bracket", BRACKET_LENGTH, BRACKET_WIDTH, BRACKET_THICKNESS)
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, BRACKET_LENGTH, RIB_HEIGHT), z=BRACKET_THICKNESS - CHAMFER_SIZE)
bracket = s3d.join(base, rib)
s3d.chamfer(bracket, CHAMFER_SIZE, angle=30)
s3d.pocket(bracket, s3d.rect(KEYWAY_WIDTH, RIB_WIDTH), depth=KEYWAY_DEPTH, on=bracket.face("top"))
side = s3d.Frame((BRACKET_LENGTH / 2, 0, BRACKET_THICKNESS / 2), normal=(1, 0, 0), up=(0, 0, 1))
s3d.pocket(bracket, s3d.rect(SLOT_WIDTH, SLOT_LENGTH), depth=SLOT_DEPTH, on=s3d.grid(1, SLOT_COUNT, 0, SLOT_SPACING, on=side))