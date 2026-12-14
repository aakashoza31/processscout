import sand3d as s3d

PLATE_WIDTH = 50
PLATE_DEPTH = 30
PLATE_THICKNESS = 5
SLOT_LENGTH = 20
SLOT_WIDTH = 5

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_DEPTH, PLATE_THICKNESS)
cutter = s3d.extrude("Slot cutter", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), 2 * PLATE_THICKNESS)
s3d.at(cutter, z=-PLATE_THICKNESS / 2)
s3d.cut(plate, cutter)
