import sand3d as s3d

BRACKET_LENGTH = 40.0
OUTER_RADIUS = 30.0
INNER_RADIUS = 20.0
HINGE_PIN_WIDTH = 12.0
HINGE_PIN_DEPTH = 6.0
SPLIT_RING_WIDTH = 2.0
SPLIT_RING_DEPTH = 1.0
SPLIT_GROOVE_WIDTH = 2.0
SPLIT_GROOVE_DEPTH = 1.0
TAP_HOLE_DIAM = 5.0
TAP_HOLE_DEPTH = 20.0

slot_center_x = (INNER_RADIUS + OUTER_RADIUS) / 2
base = s3d.tube("Bracket", 2 * OUTER_RADIUS, 2 * INNER_RADIUS, BRACKET_LENGTH)
ring_outer_radius = OUTER_RADIUS + SPLIT_RING_WIDTH / 2
ring_inner_radius = OUTER_RADIUS - SPLIT_RING_WIDTH / 2
ring = s3d.tube("Split ring", 2 * ring_outer_radius, 2 * ring_inner_radius, SPLIT_RING_DEPTH)
ring = s3d.at(ring, z=(BRACKET_LENGTH - SPLIT_RING_DEPTH) / 2)
s3d.join(base, ring)
slot = s3d.box("Hinge pin clearance slot", HINGE_PIN_WIDTH, BRACKET_LENGTH, HINGE_PIN_DEPTH)
slot = s3d.at(slot, x=slot_center_x, z=(BRACKET_LENGTH - HINGE_PIN_DEPTH) / 2)
s3d.cut(base, slot)
s3d.hole(base, TAP_HOLE_DIAM, depth=TAP_HOLE_DEPTH, on=(slot_center_x, 0))