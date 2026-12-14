import sand3d as s3d

WIDTH = 80.0
DEPTH = 30.0
HEIGHT = 12.0
RIB_THICKNESS = 2.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 6.0
RIB_SPACING = 20.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 40.0
SLOT_DEPTH = 4.0
HOLE_DIAMETER = 4.0
HOLE_OFFSET_Y = 8.0
CHAMFER = 1.0
LID_FIXER_HEIGHT = 4.0
LID_FIXER_THICKNESS = 6.0
LID_FIXER_EXTENSION = 8.0

part = s3d.at(s3d.box("Part", WIDTH, DEPTH, HEIGHT), y=4)
s3d.chamfer(part, CHAMFER, edges="top")
fixer = s3d.at(s3d.box("LidFixer", LID_FIXER_HEIGHT, LID_FIXER_EXTENSION, LID_FIXER_THICKNESS), y=-DEPTH / 2 - LID_FIXER_EXTENSION / 2 + 4, z=9)
s3d.join(part, fixer)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS), on=s3d.grid(2, 1, RIB_SPACING).move(y=4), z=HEIGHT)
s3d.join(part, ribs)
slot_cutter = s3d.at(s3d.extrude("SlotCutter", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), HEIGHT), y=4, z=HEIGHT / 2 - SLOT_DEPTH / 2)
s3d.cut(part, slot_cutter)
s3d.hole(part, HOLE_DIAMETER, on=s3d.grid(3, 1, 30).move(y=HOLE_OFFSET_Y + 4))