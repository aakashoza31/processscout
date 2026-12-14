import sand3d as s3d

CASE_LENGTH = 80.0
CASE_WIDTH = 50.0
CASE_HEIGHT = 20.0
WALL_THICKNESS = 2.0
LATCH_TAB_WIDTH = 15.0
LATCH_TAB_HEIGHT = 5.0
LATCH_TAB_THICKNESS = 2.0
SNAP_SLOT_HEIGHT = 0.6
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_SPACING = 30.0
MOUNT_HOLE_OFFSET = 10.0
CHAMFER_SIZE = 0.5

case = s3d.box("Case", CASE_LENGTH, CASE_WIDTH, CASE_HEIGHT)
case = s3d.shell(case, WALL_THICKNESS, open="top bottom")
latch_profile = s3d.rect(LATCH_TAB_WIDTH, LATCH_TAB_HEIGHT)
latch = s3d.extrude("Latch", latch_profile, LATCH_TAB_THICKNESS)
latch = s3d.at(latch, x=0, y=CASE_WIDTH / 2 + LATCH_TAB_THICKNESS, z=CASE_HEIGHT / 2, rx=90)
slot_profile = s3d.rect(LATCH_TAB_WIDTH - 2 * WALL_THICKNESS, SNAP_SLOT_HEIGHT)
slot = s3d.extrude("Latch slot tool", slot_profile, LATCH_TAB_THICKNESS + 0.1)
slot = s3d.at(slot, x=0, y=CASE_WIDTH / 2 + LATCH_TAB_THICKNESS - (LATCH_TAB_THICKNESS + 0.1) / 2, z=CASE_HEIGHT / 2 + LATCH_TAB_HEIGHT / 2, rx=90)
latch = s3d.cut(latch, slot)
case = s3d.join(case, latch)
s3d.chamfer(case, CHAMFER_SIZE, angle=30)