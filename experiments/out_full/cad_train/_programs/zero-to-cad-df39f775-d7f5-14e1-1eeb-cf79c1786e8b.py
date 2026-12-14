import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 60.0
PLATE_THICKNESS = 5.0
PIN_DIAMETER = 12.0
PIN_HEIGHT = 8.0
HOLE_DIAMETER = 6.0
HOLE_ROWS = 3
HOLE_COLS = 4
HOLE_PITCH_X = 20.0
HOLE_PITCH_Y = 20.0
SLOT_LENGTH = 40.0
SLOT_WIDTH = 6.0
SLOT_MARGIN = 10.0
CHAMFER_SIZE = 0.8
FILLET_RADIUS = 3.0

plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH, r=FILLET_RADIUS), PLATE_THICKNESS)
pin = s3d.at(s3d.cylinder("pin", PIN_DIAMETER, PIN_HEIGHT), z=PLATE_THICKNESS / 2)
s3d.join(plate, pin)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_PITCH_X, HOLE_PITCH_Y))
slot_x = PLATE_WIDTH / 2 - SLOT_MARGIN
slot = s3d.extrude("slot cutter", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS + 2 * PIN_HEIGHT + 2)
slot = s3d.at(slot, x=slot_x, z=-PLATE_THICKNESS / 2 - PIN_HEIGHT - 1)
s3d.cut(plate, slot, s3d.transform(s3d.copy(slot), mirror="x"))
s3d.chamfer(plate, CHAMFER_SIZE, angle=30)