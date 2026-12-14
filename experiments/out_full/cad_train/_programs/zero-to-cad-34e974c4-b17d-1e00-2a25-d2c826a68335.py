import sand3d as s3d

BODY_OUTER_DIAMETER = 60.0
BODY_HEIGHT = 40.0
WALL_THICKNESS = 4.0
BASE_HEIGHT = 8.0
RECESS_DIAMETER = 30.0
RECESS_DEPTH = 6.0
SNAP_ARM_WIDTH = 12.0
SNAP_ARM_HEIGHT = 10.0
SNAP_ARM_THICKNESS = 3.0
SNAP_ARM_GAP = 2.0
CHAMFER_SIZE = 1.0

body_depth = BODY_HEIGHT - BASE_HEIGHT
inner_diameter = BODY_OUTER_DIAMETER - 2 * WALL_THICKNESS
body = s3d.tube("Body", BODY_OUTER_DIAMETER, inner_diameter, body_depth)
s3d.at(body, z=BASE_HEIGHT)
s3d.chamfer(body, CHAMFER_SIZE, angle=30)

latch = s3d.box("Latch", SNAP_ARM_THICKNESS, SNAP_ARM_WIDTH, SNAP_ARM_HEIGHT)
latch_x = BODY_OUTER_DIAMETER / 2 - SNAP_ARM_THICKNESS / 2
latch_z = BASE_HEIGHT + body_depth / 2
latch = s3d.at(latch, x=latch_x, z=latch_z - SNAP_ARM_HEIGHT / 2)
s3d.join(body, latch)
slot = s3d.box("Latch slot", SNAP_ARM_THICKNESS + 2 * CHAMFER_SIZE, SNAP_ARM_WIDTH - 2 * SNAP_ARM_GAP, SNAP_ARM_HEIGHT - SNAP_ARM_GAP)
slot = s3d.at(slot, x=latch_x, z=latch_z - (SNAP_ARM_HEIGHT - SNAP_ARM_GAP) / 2)
s3d.cut(body, slot)