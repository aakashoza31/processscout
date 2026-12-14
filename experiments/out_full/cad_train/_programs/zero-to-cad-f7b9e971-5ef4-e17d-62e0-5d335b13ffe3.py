import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 30.0
BASE_THICKNESS = 8.0
RIB_HEIGHT = 5.0
RIB_WIDTH = 6.0
FILLET_RADIUS = 1.0
MOUNT_HOLE_DIAMETER = 8.0
MOUNT_HOLE_OFFSET = 30.0
SLOT_WIDTH = 5.0
SLOT_LENGTH = 30.0

base = s3d.cylinder("Base", OUTER_DIAMETER, BASE_THICKNESS)
rib = s3d.tube("Raised rib", INNER_DIAMETER + 2 * RIB_WIDTH, INNER_DIAMETER, RIB_HEIGHT)
rib = s3d.at(rib, z=BASE_THICKNESS)
s3d.fillet(rib, FILLET_RADIUS, edges="all")
s3d.join(base, rib)
s3d.hole(base, INNER_DIAMETER)
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * MOUNT_HOLE_OFFSET, 2 * MOUNT_HOLE_OFFSET))
slot = s3d.extrude("Central slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), BASE_THICKNESS + RIB_HEIGHT + 2 * FILLET_RADIUS)
slot = s3d.at(slot, z=-FILLET_RADIUS)
s3d.cut(base, slot)