import sand3d as s3d

PLATE_WIDTH = 48.0
PLATE_LENGTH = 114.5
PLATE_THICKNESS = 1.3
SLOT_WIDTH = 4.5
SLOT_RADIUS = SLOT_WIDTH / 2
SLOT_LEFT = -17.64
FLANGE_LENGTH = 77.0
FLANGE_HEIGHT = 17.0

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_LENGTH, PLATE_THICKNESS)
plate = s3d.at(plate, z=FLANGE_HEIGHT)
# Sketch-measured (low y, high y, right semicircle centre x) for each diagonal slot, mm.
slot_rows = [
    (-22.24, -17.74, 13.92),
    (-13.74, -9.24, 9.98),
    (-5.24, -0.74, 6.04),
    (3.26, 7.76, 2.10),
    (11.76, 16.26, -2.56),
    (20.26, 24.76, -5.78),
    (28.76, 33.26, -9.72),
    (37.26, 41.76, -13.66),
    (45.76, 50.26, -17.60),
]
for y_low, y_high, x_right in slot_rows:
    low_center = y_low + SLOT_RADIUS
    high_center = y_high - SLOT_RADIUS
    length = high_center - low_center + SLOT_WIDTH
    slot = s3d.extrude("slot cutter", s3d.slot(length, SLOT_WIDTH), PLATE_THICKNESS + 2)
    slot = s3d.at(slot, x=(SLOT_LEFT + x_right) / 2, y=(low_center + high_center) / 2, z=FLANGE_HEIGHT - 1)
    s3d.cut(plate, slot)
flange = s3d.box("Flange", 1.5, FLANGE_LENGTH, FLANGE_HEIGHT)
flange = s3d.at(flange, x=-PLATE_WIDTH / 2 + 0.75, y=3.75)
