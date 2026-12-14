import sand3d as s3d

HALF_WIDTH = 40.0
PLATE_LENGTH = 100.0
THICKNESS = 3.0
CORNER_RADIUS = 10.0
SLOT_CENTER_X = 31.77
SLOT_RADIUS = 2.5
SLOT_TOP_Y = 60.05
SLOT_BOTTOM_Y = 13.36
HOLE_DIAMETER = 3.0
HOLE_Y_LOW = 25.0
HOLE_Y_HIGH = 49.0

plate = s3d.extrude("Plate", s3d.rect(2 * HALF_WIDTH, PLATE_LENGTH, r=CORNER_RADIUS), THICKNESS)
plate = s3d.at(plate, y=PLATE_LENGTH / 2)
slot_length = SLOT_TOP_Y - SLOT_BOTTOM_Y + 2 * SLOT_RADIUS
slot_y = (SLOT_TOP_Y + SLOT_BOTTOM_Y) / 2
slots = s3d.extrude("Slot cutter", s3d.slot(slot_length, 2 * SLOT_RADIUS), THICKNESS + 2)
slots = s3d.at(slots, x=SLOT_CENTER_X, y=slot_y, z=-1)
slots_left = s3d.transform(s3d.copy(slots), mirror="x")
s3d.cut(plate, slots, slots_left)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, 40.0, 24.0).move(y=37.0))