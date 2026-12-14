import sand3d as s3d

OUTER_RADIUS = 28.5
INNER_RADIUS = 25.0
RING_DEPTH = 10.0
RING_OFFSET = 25.0
HOLE_DIAMETER = 8.0
HOLE_POSITION = -7.83
RADIAL_CLEARANCE = 10.0
RING_SEGMENTS = 128

ring = s3d.tube("AnnularExtrusion", 2 * OUTER_RADIUS, 2 * INNER_RADIUS, RING_DEPTH)
hole_length = 2 * OUTER_RADIUS + 2 * RADIAL_CLEARANCE
cutter = s3d.cylinder("ThroughHole", HOLE_DIAMETER, hole_length)
cutter = s3d.at(cutter, x=-hole_length / 2, y=HOLE_POSITION, z=RING_DEPTH / 2, ry=90)
s3d.cut(ring, cutter)