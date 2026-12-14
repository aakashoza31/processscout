import sand3d as s3d

OUTER_WIDTH = 25.0
OUTER_LENGTH = 800.0
PLATE_DEPTH = 25.0
SLOT_WIDTH = 10.0
SLOT_TOP_CENTER = 375.5
SLOT_BOTTOM_CENTER = -99.5
SLOT_LENGTH = SLOT_TOP_CENTER - SLOT_BOTTOM_CENTER + SLOT_WIDTH
SLOT_CENTER = (SLOT_TOP_CENTER + SLOT_BOTTOM_CENTER) / 2

plate = s3d.extrude("Plate", s3d.slot(OUTER_LENGTH, OUTER_WIDTH), PLATE_DEPTH)
s3d.at(plate, rz=90)
cutter = s3d.extrude("Slot cutter", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), 75)
s3d.at(cutter, z=-25, rz=90, y=SLOT_CENTER)
s3d.cut(plate, cutter)