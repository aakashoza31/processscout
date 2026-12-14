import sand3d as s3d

BAR_HALF_LENGTH = 10.0
BAR_WIDTH = 1.0
INNER_RING_INNER_RADIUS = 4.75
INNER_RING_OUTER_RADIUS = 5.25
OUTER_RING_INNER_RADIUS = 9.75
OUTER_RING_OUTER_RADIUS = 10.25
CENTER_HOLE_RADIUS = 1.0
THICKNESS = 1.0
OFFSET = 25.0

part = s3d.box("spokes", 2 * BAR_HALF_LENGTH, BAR_WIDTH, THICKNESS)
crossbar = s3d.box("crossbar", BAR_WIDTH, 2 * BAR_HALF_LENGTH, THICKNESS)
s3d.join(part, crossbar)
inner_ring = s3d.tube("inner rim", 2 * INNER_RING_OUTER_RADIUS, 2 * INNER_RING_INNER_RADIUS, THICKNESS)
outer_ring = s3d.tube("outer rim", 2 * OUTER_RING_OUTER_RADIUS, 2 * OUTER_RING_INNER_RADIUS, THICKNESS)
s3d.join(part, inner_ring, outer_ring)
s3d.hole(part, 2 * CENTER_HOLE_RADIUS)
