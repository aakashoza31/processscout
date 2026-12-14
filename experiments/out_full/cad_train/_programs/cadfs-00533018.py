import sand3d as s3d

OUTER_RADIUS = 25.0
BORE_RADIUS = 9.0
SLOT_WIDTH = 2.7
SLOT_INNER_RADIUS = 13.8
SLOT_COUNT = 8
PLATE_THICKNESS = 3.0
PLANE_OFFSET = 25.0
RADIAL_SEGMENTS = 128

plate = s3d.extrude("Slotted plate", s3d.circle(OUTER_RADIUS * 2), PLATE_THICKNESS)
s3d.hole(plate, BORE_RADIUS * 2)
slot_length = OUTER_RADIUS - SLOT_INNER_RADIUS + SLOT_WIDTH
slot_center_radius = SLOT_INNER_RADIUS + slot_length / 2
slot = s3d.box("slot cutter", slot_length, SLOT_WIDTH, PLATE_THICKNESS * 3)
slot = s3d.at(slot, z=-PLATE_THICKNESS)
s3d.cut(plate, s3d.at(slot, on=s3d.ring(SLOT_COUNT, slot_center_radius)) )