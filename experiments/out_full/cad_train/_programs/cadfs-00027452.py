import sand3d as s3d

HALF_WIDTH = 13
HALF_LENGTH = 16
PLATE_THICKNESS = 5.2
SLOT_WIDTH = 0.5
SLOT_HEIGHT = 0.5
SLOT_DEPTH = 0.5
SLOT_CENTER_Z = 2.6

plate = s3d.box("Plate", 2 * HALF_WIDTH, 2 * HALF_LENGTH, PLATE_THICKNESS)
cutter = s3d.at(s3d.box("Side slot cutter", SLOT_WIDTH, SLOT_DEPTH, SLOT_HEIGHT), y=HALF_LENGTH - SLOT_DEPTH / 2, z=SLOT_CENTER_Z)
s3d.cut(plate, cutter)