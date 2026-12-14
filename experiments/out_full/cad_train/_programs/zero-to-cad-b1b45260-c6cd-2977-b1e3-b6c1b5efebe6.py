import sand3d as s3d

BASE_SIZE = 80.0
TOP_DIAMETER = 40.0
COLUMN_HEIGHT = 80.0
LOFT_STEPS = 5
STEP_HEIGHT = COLUMN_HEIGHT / LOFT_STEPS
CHAMFER_SIZE = 2.0
THROUGH_HOLE_DIAMETER = 20.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET = 20.0
SLOT_WIDTH = 10.0
SLOT_DEPTH = BASE_SIZE / 2

body = s3d.loft("LoftedColumn",
    s3d.at(s3d.rect(BASE_SIZE, BASE_SIZE), z=0),
    s3d.at(s3d.rect(72.0, 72.0), z=16.0),
    s3d.at(s3d.rect(64.0, 64.0), z=48.0),
    s3d.at(s3d.rect(56.0, 56.0), z=96.0),
    s3d.at(s3d.rect(48.0, 48.0), z=160.0),
    s3d.at(s3d.circle(TOP_DIAMETER), z=240.0))
s3d.hole(body, THROUGH_HOLE_DIAMETER)
s3d.hole(body, MOUNT_HOLE_DIAMETER, on=[(-MOUNT_HOLE_OFFSET, -MOUNT_HOLE_OFFSET), (MOUNT_HOLE_OFFSET, MOUNT_HOLE_OFFSET)])
slot = s3d.at(s3d.box("slot tool", SLOT_WIDTH, SLOT_DEPTH, COLUMN_HEIGHT / 4), z=COLUMN_HEIGHT / 2 - COLUMN_HEIGHT / 8)
s3d.cut(body, slot)
s3d.chamfer(body, CHAMFER_SIZE, angle=1)
