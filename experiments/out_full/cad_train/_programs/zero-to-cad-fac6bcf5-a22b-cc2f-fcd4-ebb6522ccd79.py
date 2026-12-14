import sand3d as s3d

OUTER_RADIUS = 30.0
INNER_RADIUS = 12.0
LENGTH = 80.0
HALF_LENGTH = LENGTH / 2.0
SLOT_WIDTH = 12.0
SLOT_LENGTH = 20.0
SLOT_CLEARANCE = 1.0
SLOT_DEPTH = OUTER_RADIUS - INNER_RADIUS - SLOT_CLEARANCE
MOUNT_HOLE_DIA = 5.0
MOUNT_OFFSET = 15.0
RIB_THICKNESS = 5.0

base = s3d.cylinder("Base", OUTER_RADIUS * 2, LENGTH)
s3d.hole(base, INNER_RADIUS * 2, on=s3d.Frame((0, 0, LENGTH - HALF_LENGTH / 2)), depth=HALF_LENGTH / 2)
# The original bore occupies z=0..40 after shifting; the annular rib fills that interval except its bore.
# Thus the surviving open bore is the top 20 mm.
s3d.hole(base, INNER_RADIUS * 2, on=s3d.Frame((0, 0, LENGTH)), depth=HALF_LENGTH / 2)
slot = s3d.box("Slot cutter", SLOT_DEPTH, SLOT_LENGTH, SLOT_WIDTH)
slot = s3d.at(slot, x=OUTER_RADIUS - SLOT_DEPTH / 2, z=HALF_LENGTH - SLOT_WIDTH / 2)
slot_other = s3d.transform(s3d.copy(slot), mirror="x")
s3d.cut(base, slot, slot_other)
s3d.hole(base, MOUNT_HOLE_DIA, depth=OUTER_RADIUS * 2, on=[s3d.Frame((0, HALF_LENGTH - MOUNT_OFFSET, HALF_LENGTH), normal=(1, 0, 0)), s3d.Frame((0, -HALF_LENGTH + MOUNT_OFFSET, HALF_LENGTH), normal=(1, 0, 0))])