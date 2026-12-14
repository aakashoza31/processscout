import sand3d as s3d

PLATE_LENGTH = 368.3
PLATE_WIDTH = 228.6
PLATE_THICKNESS = 25.4
SLOT_RADIUS = 4.77
SLOT_HALF_STRAIGHT = 9.525
SLOT_LENGTH = 2 * (SLOT_RADIUS + SLOT_HALF_STRAIGHT)
SLOT_X = 165.1
SLOT_Y_BOTTOM = -76.86
SLOT_Y_MIDDLE = 0.749
SLOT_Y_TOP = 75.45

plate = s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
cutter = s3d.extrude("Slot cutter", s3d.slot(SLOT_LENGTH, 2 * SLOT_RADIUS), 3 * PLATE_THICKNESS)
cutter = s3d.at(cutter, z=-PLATE_THICKNESS, rz=90)
frames = [s3d.Frame((x, y, 0)) for x in (-SLOT_X, SLOT_X) for y in (SLOT_Y_BOTTOM, SLOT_Y_MIDDLE, SLOT_Y_TOP)]
s3d.cut(plate, s3d.at(cutter, on=frames))