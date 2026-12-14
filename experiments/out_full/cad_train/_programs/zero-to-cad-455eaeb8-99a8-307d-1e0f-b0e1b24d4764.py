import sand3d as s3d

OUTER_WIDTH = 60.0
OUTER_HEIGHT = 30.0
LENGTH = 40.0
SLOT_DEPTH = 3.0
SLOT_HEIGHT = OUTER_HEIGHT - 10.0
SLOT_LENGTH = LENGTH - 10.0

base = s3d.box("Base", OUTER_WIDTH, LENGTH, OUTER_HEIGHT)
cutter = s3d.box("Slot cutter", SLOT_DEPTH, SLOT_LENGTH, SLOT_HEIGHT)
cutter = s3d.at(cutter, x=-OUTER_WIDTH / 2 + SLOT_DEPTH / 2, z=OUTER_HEIGHT / 2 - SLOT_HEIGHT / 2)
s3d.cut(base, cutter)