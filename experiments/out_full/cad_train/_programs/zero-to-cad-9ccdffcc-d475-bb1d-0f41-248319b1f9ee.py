import sand3d as s3d
PLATE_WIDTH = 80
PLATE_DEPTH = 60
PLATE_THICKNESS = 8
CHAMFER = 1
HOLE_DIAMETER = 8
HOLE_PITCH_X = 20
HOLE_PITCH_Y = 25
HOLE_COLS = 4
HOLE_ROWS = 2
SLOT_LENGTH = PLATE_DEPTH * 0.7
SLOT_WIDTH = 4
SLOT_MARGIN = 10
SLOT_OFFSET = PLATE_WIDTH / 2 - SLOT_MARGIN
plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH, chamfer=CHAMFER), PLATE_THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_PITCH_X, HOLE_PITCH_Y))
slots = s3d.extrude("slots", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS, both=True)
slots = s3d.at(slots, x=SLOT_OFFSET, z=PLATE_THICKNESS / 2)
slot_other = s3d.at(s3d.copy(slots), x=-SLOT_OFFSET)
s3d.cut(plate, slots, slot_other)