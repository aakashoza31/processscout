import sand3d as s3d

OUTER_RADIUS = 17.4625
SLOT_RADIUS = 7.1501
SLOT_END_Y = -15.93
BOLT_HOLE_RADIUS = 1.9812
BOLT_HOLE_OFFSET = 13.5001
TOP_HOLE_Y = 13.4874
THICKNESS = 3.175

plate = s3d.extrude("Plate", s3d.circle(2 * OUTER_RADIUS), THICKNESS)
s3d.hole(plate, 2 * SLOT_RADIUS)
slot_length = OUTER_RADIUS - SLOT_END_Y
slot = s3d.extrude("Slot cutter", s3d.rect(2 * SLOT_RADIUS, slot_length), THICKNESS * 2)
slot = s3d.at(slot, y=SLOT_END_Y / 2, z=-THICKNESS / 2)
s3d.cut(plate, slot)
s3d.hole(plate, 2 * BOLT_HOLE_RADIUS, on=[(0, TOP_HOLE_Y), (-BOLT_HOLE_OFFSET, 0), (BOLT_HOLE_OFFSET, 0)])