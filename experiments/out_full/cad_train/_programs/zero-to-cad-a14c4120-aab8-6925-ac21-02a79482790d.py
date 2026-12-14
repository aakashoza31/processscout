import sand3d as s3d

BODY_LENGTH = 80.0
BODY_HEIGHT = 20.0
BODY_THICKNESS = 12.0
CORNER_RADIUS = 5.0
SLOT_LENGTH = 50.0
SLOT_WIDTH = 8.0
PIN_HOLE_DIAMETER = 4.0
CHAMFER_DISTANCE = 0.8
PIN_HOLE_OFFSET = 20.0

body = s3d.extrude("Body", s3d.rect(BODY_LENGTH + 2 * CHAMFER_DISTANCE, BODY_HEIGHT + 2 * CHAMFER_DISTANCE, r=CORNER_RADIUS), BODY_THICKNESS)
body = s3d.transform(body, rx=90, y=BODY_THICKNESS / 2, z=(BODY_HEIGHT + 2 * CHAMFER_DISTANCE) / 2)
body = s3d.chamfer(body, CHAMFER_DISTANCE, edges="bottom")
slot = s3d.extrude("Slot tool", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), BODY_THICKNESS)
slot = s3d.transform(slot, rx=90, y=BODY_THICKNESS / 2, z=(BODY_HEIGHT + 2 * CHAMFER_DISTANCE) / 2)
s3d.cut(body, slot)