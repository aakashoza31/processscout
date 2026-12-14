import sand3d as s3d

OUTER_DIAMETER = 100.0
INNER_DIAMETER = 70.0
THICKNESS = 5.0
SLOT_WIDTH = 4.0
NUM_SLOTS = 12
SLOT_DEPTH_FACTOR = 0.8

outer_radius = OUTER_DIAMETER / 2
inner_radius = INNER_DIAMETER / 2
radial_depth = outer_radius - inner_radius
slot_depth = radial_depth * SLOT_DEPTH_FACTOR
slot_center_radius = inner_radius + slot_depth / 2
plate = s3d.tube("result", OUTER_DIAMETER, INNER_DIAMETER, THICKNESS)
slot = s3d.extrude("slot", s3d.rect(SLOT_WIDTH, slot_depth), THICKNESS + THICKNESS / 10)
slot = s3d.at(slot, z=-THICKNESS / 20)
s3d.cut(plate, s3d.at(slot, on=s3d.ring(NUM_SLOTS, slot_center_radius)))