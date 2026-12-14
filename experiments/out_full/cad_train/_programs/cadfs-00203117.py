import sand3d as s3d

PLATE_LENGTH = 1091
PLATE_WIDTH = 542
PLATE_THICKNESS = 25
SLOT_RADIUS = 6
SLOT_START_CENTER = 70
SLOT_END_CENTER = 1021
SLOT_ROWS = [499.25, 456.5, 413.75, 327.44, 214.56, 128.25, 85.5, 42.75]

plate = s3d.box("Slotted plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
slots = s3d.poly([
    (SLOT_START_CENTER - PLATE_LENGTH / 2, -SLOT_RADIUS),
    (SLOT_END_CENTER - PLATE_LENGTH / 2, -SLOT_RADIUS),
    s3d.arc(center=(SLOT_END_CENTER - PLATE_LENGTH / 2, 0), r=SLOT_RADIUS, start=-90, end=90),
    (SLOT_START_CENTER - PLATE_LENGTH / 2, SLOT_RADIUS),
    s3d.arc(center=(SLOT_START_CENTER - PLATE_LENGTH / 2, 0), r=SLOT_RADIUS, start=90, end=270),
])
cutter = s3d.extrude("Slot cutter", slots, PLATE_THICKNESS + 4, both=True)
s3d.cut(plate, s3d.at(cutter, on=[s3d.Frame((0, row - PLATE_WIDTH / 2, 0)) for row in SLOT_ROWS]))