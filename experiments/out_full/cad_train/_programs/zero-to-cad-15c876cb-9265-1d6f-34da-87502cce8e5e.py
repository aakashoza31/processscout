import sand3d as s3d

OUTER_DIAMETER = 80
THICKNESS = 5
HOLE_DIAMETER = 20
SLOT_WIDTH = 3
SLOT_LENGTH = 15
SLOT_SPACING = 25
SLOTS_ROWS = 2
SLOTS_COLS = 3

plate = s3d.extrude("Plate", s3d.circle(OUTER_DIAMETER), THICKNESS)
s3d.hole(plate, HOLE_DIAMETER)
slots = s3d.at(s3d.box("slot", SLOT_LENGTH, SLOT_WIDTH, THICKNESS), z=0, on=s3d.grid(SLOTS_COLS, SLOTS_ROWS, SLOT_SPACING, SLOT_SPACING * 3**0.5 / 2, stagger=True))
s3d.cut(plate, slots)