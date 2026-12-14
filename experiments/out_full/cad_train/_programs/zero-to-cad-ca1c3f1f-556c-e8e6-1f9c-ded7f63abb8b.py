import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 40.0
PLATE_THICKNESS = 5.0
CUTOUT_DIAMETER = 30.0
HOLE_DIAMETER = 2.0
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 12.0
BORDER_CHAMFER = 1.0
SLOT_WIDTH = 5.0
SLOT_LENGTH = PLATE_HEIGHT * 0.2
SLOT_OFFSET_X = PLATE_WIDTH / 2 - SLOT_WIDTH / 2 - 5.0

plate = s3d.box("plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
s3d.hole(plate, CUTOUT_DIAMETER)
slot = s3d.extrude("slot", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), PLATE_THICKNESS)
slots = s3d.at(slot, on=[s3d.Frame((-SLOT_OFFSET_X, 0, 0)), s3d.Frame((SLOT_OFFSET_X, 0, 0))])
s3d.cut(plate, slots)
s3d.chamfer(plate, BORDER_CHAMFER, edges="top")