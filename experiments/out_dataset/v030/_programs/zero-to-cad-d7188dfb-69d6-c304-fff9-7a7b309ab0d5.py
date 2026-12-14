import sand3d as s3d

ARM_LENGTH = 80.0
TUBE_OUTER = 20.0
WALL_THICKNESS = 2.0
CHAMFER_SIZE = 1.0
SLOT_WIDTH = 4.0
SLOT_HEIGHT = 8.0
SLOT_SPACING = 12.0
NUM_SLOTS = 5
SLOT_DEPTH = WALL_THICKNESS + 0.5
HOLE_DIAMETER = 5.0
HOLE_SPACING = 30.0

body = s3d.extrude("Tube", s3d.rect(TUBE_OUTER, TUBE_OUTER, chamfer=CHAMFER_SIZE), ARM_LENGTH)
s3d.pocket(body, s3d.rect(TUBE_OUTER - 2 * WALL_THICKNESS, TUBE_OUTER - 2 * WALL_THICKNESS, chamfer=CHAMFER_SIZE), depth=ARM_LENGTH + 1, on=body.face("top"))
s3d.pocket(body, s3d.rect(SLOT_WIDTH + 1, SLOT_HEIGHT + 1), depth=SLOT_DEPTH + 1, on=body.face("+Y"))