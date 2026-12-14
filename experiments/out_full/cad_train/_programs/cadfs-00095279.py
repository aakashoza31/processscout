import sand3d as s3d

PLATE_SIDE = 152.4
PLATE_THICKNESS = 6.35
SLOT_WIDTH = 6.35
SLOT_LENGTH = 50.8
SLOT_X_INNER = 67.29
SLOT_X_OUTER = 73.64
SLOT_Y_INNER = 19.05
SLOT_Y_OUTER = 69.85

plate = s3d.box("Plate", PLATE_SIDE, PLATE_SIDE, PLATE_THICKNESS)
slot_center_x = (SLOT_X_INNER + SLOT_X_OUTER) / 2
slot_center_y = (SLOT_Y_INNER + SLOT_Y_OUTER) / 2
cutter = s3d.box("Slot cutter", SLOT_WIDTH, SLOT_LENGTH, PLATE_THICKNESS * 2)
cutters = s3d.at(cutter, on=s3d.grid(2, 2, 2 * slot_center_x, 2 * slot_center_y))
s3d.cut(plate, cutters)