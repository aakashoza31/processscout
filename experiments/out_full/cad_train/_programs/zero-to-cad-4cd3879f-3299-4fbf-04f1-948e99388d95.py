import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 30.0
THICKNESS = 15.0
RIB_PROTRUSION = 5.0
RIB_WIDTH = 4.0
RIB_COUNT = 12
RIB_OVERLAP = 0.5
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_OFFSET = 20.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 5.0

ring = s3d.cylinder("Ring", OUTER_DIAMETER, THICKNESS)
rib_center_offset = RIB_PROTRUSION / 2 - RIB_OVERLAP
rib = s3d.box("rib", RIB_PROTRUSION, RIB_WIDTH, THICKNESS)
ribs = s3d.at(rib, x=rib_center_offset, on=s3d.ring(RIB_COUNT, OUTER_DIAMETER / 2))
s3d.join(ring, ribs)
s3d.hole(ring, INNER_DIAMETER)
s3d.hole(ring, MOUNT_HOLE_DIAMETER, on=s3d.ring(4, MOUNT_HOLE_OFFSET))
s3d.cut(ring, s3d.at(s3d.box("slot cutter", SLOT_LENGTH, SLOT_WIDTH, THICKNESS + 2.0), z=-1.0))