import sand3d as s3d

OUTER_DIAMETER = 70
RING_THICKNESS = 10
INNER_DIAMETER = 30
TAPER_EXTRA_DIAMETER = 20
LARGER_DIAMETER = INNER_DIAMETER + TAPER_EXTRA_DIAMETER
TAPER_LENGTH = 60
RIB_HEIGHT = 5
RIB_WIDTH = 4
RIB_OFFSET = 2
SLOT_LENGTH = 20
SLOT_WIDTH = 3
SLOT_DEPTH = RING_THICKNESS + 2

rib_outer_radius = OUTER_DIAMETER / 2 - RIB_OFFSET
rib_inner_radius = rib_outer_radius - RIB_WIDTH
slot_center_radius = OUTER_DIAMETER / 2 - RIB_WIDTH - SLOT_WIDTH / 2

base = s3d.cylinder("Spacer", OUTER_DIAMETER, RING_THICKNESS)
rib = s3d.tube("rib", 2 * rib_outer_radius, 2 * rib_inner_radius, RIB_HEIGHT)
rib = s3d.at(rib, z=RING_THICKNESS)
s3d.join(base, rib)
slot = s3d.box("slot", SLOT_WIDTH, SLOT_LENGTH, SLOT_DEPTH)
slots = s3d.at(slot, on=s3d.ring(4, slot_center_radius), z=-1)
s3d.cut(base, slots)
