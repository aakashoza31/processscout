import sand3d as s3d

BODY_LENGTH = 70
BODY_THICKNESS = 8
BODY_HEIGHT = 30
FILLET_RADIUS = 2
CHAMFER_DISTANCE = 1
SLOT_WIDTH = 12
SLOT_HEIGHT = 20
MOUNT_HOLE_DIAMETER = 5
MOUNT_HOLE_SPACING = 30
POCKET_WIDTH = 20
POCKET_HEIGHT = 10
POCKET_DEPTH = 4

body = s3d.box("Body", BODY_THICKNESS, BODY_HEIGHT, BODY_LENGTH)
s3d.pocket(body, s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), depth=BODY_THICKNESS / 2, on=s3d.Frame((0, BODY_HEIGHT / 2, BODY_LENGTH / 2), normal=(0, 1, 0)))
s3d.pocket(body, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), depth=POCKET_DEPTH, on=s3d.Frame((0, 0, 0), normal=(0, -1, 0)))
s3d.fillet(body, FILLET_RADIUS, edges="top")
s3d.chamfer(body, CHAMFER_DISTANCE, edges="bottom")