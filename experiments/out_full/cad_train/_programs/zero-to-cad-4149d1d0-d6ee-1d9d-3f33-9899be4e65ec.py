import sand3d as s3d

RIB_HALF_LENGTH = 35.0
RIB_HALF_WIDTH = 3.0
WORKPLANE_OFFSET = -8.0
RIB_EXTRUDE = 5.0
CENTER_REFERENCE = 60.0
CENTER_OFFSET = 10.0
SLOT_WIDTH = 20.0
SLOT_DEPTH = 2.0
CUT_BLIND_DEPTH = 2.0
CLEARANCE = min(SLOT_WIDTH, SLOT_DEPTH) * 0.01

rib_length = 2 * RIB_HALF_LENGTH
rib_width = 2 * RIB_HALF_WIDTH
rib_center_y = -0.5 * CENTER_REFERENCE + CENTER_OFFSET
rib = s3d.box("rib", rib_length, rib_width, RIB_EXTRUDE)
rib = s3d.at(rib, y=rib_center_y)
slot = s3d.box("slot cutter", SLOT_WIDTH, SLOT_DEPTH, CUT_BLIND_DEPTH + CLEARANCE)
slot = s3d.at(slot, y=rib_center_y, z=RIB_EXTRUDE - CUT_BLIND_DEPTH)
s3d.cut(rib, slot)