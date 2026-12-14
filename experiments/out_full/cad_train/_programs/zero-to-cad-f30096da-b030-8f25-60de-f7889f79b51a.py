import sand3d as s3d

BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 50.0
BRACKET_THICKNESS = 8.0
SLOT_MARGIN = 10.0
VENT_SLOT_WIDTH = 30.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_OFFSET = 18.0
CHAMFER_DISTANCE = 0.2

slot_length = BRACKET_LENGTH - 2 * SLOT_MARGIN
mount_y = BRACKET_WIDTH / 2 - 5.0
mount_x = BRACKET_LENGTH / 2 - MOUNT_HOLE_OFFSET
plate = s3d.extrude("Bracket", s3d.rect(BRACKET_LENGTH, BRACKET_WIDTH, chamfer=CHAMFER_DISTANCE), BRACKET_THICKNESS)
s3d.pocket(plate, s3d.rect(slot_length, VENT_SLOT_WIDTH), depth=BRACKET_THICKNESS - 2, on=plate.face("bottom"))
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, 2 * mount_x).move(y=mount_y))