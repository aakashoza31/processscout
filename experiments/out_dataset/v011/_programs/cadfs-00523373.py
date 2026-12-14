import sand3d as s3d

OUTER_DIAMETER = 30.48
INNER_DIAMETER = 26.924
RING_DEPTH = 6.35
CROSS_HOLE_DIAMETER = 3.302
CROSS_HOLE_HALF_DEPTH = 14.732

ring = s3d.tube("Ring", OUTER_DIAMETER, INNER_DIAMETER, RING_DEPTH)
cross_hole = s3d.at(s3d.cylinder("Transverse hole", CROSS_HOLE_DIAMETER, 2 * CROSS_HOLE_HALF_DEPTH), z=RING_DEPTH / 2, ry=90)
s3d.cut(ring, cross_hole)