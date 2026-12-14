import sand3d as s3d

BASE_WIDTH = 80
BASE_LENGTH = 40
THICKNESS = 4
SLOT_WIDTH = 2
SLOT_LENGTH = 36

base = s3d.box("Base", BASE_WIDTH, BASE_LENGTH, THICKNESS)
cutter = s3d.extrude("SlotCutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), THICKNESS + 2 * THICKNESS)
s3d.cut(base, cutter)