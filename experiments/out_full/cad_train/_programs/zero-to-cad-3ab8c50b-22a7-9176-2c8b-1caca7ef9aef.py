import sand3d as s3d

OUTER_RADIUS = 45.0
INNER_RADIUS = 30.0
THICKNESS = 10.0
VENT_DIAMETER = 20.0
SNAP_COUNT = 12
SLOT_WIDTH = 3.0
SNAP_DEPTH = 2.0
SLOT_EXTRA_DEPTH = 2.0
SLOT_Z_OFFSET = -1.0

spacer = s3d.cylinder("Spacer", 2 * OUTER_RADIUS, THICKNESS)
s3d.hole(spacer, 2 * INNER_RADIUS)
slot = s3d.box("SlotCutter", SNAP_DEPTH, SLOT_WIDTH, THICKNESS + SLOT_EXTRA_DEPTH)
slot = s3d.at(slot, z=SLOT_Z_OFFSET)
s3d.cut(spacer, s3d.at(slot, on=s3d.ring(SNAP_COUNT, OUTER_RADIUS - SNAP_DEPTH / 2)))