import sand3d as s3d

OUTER_RADIUS = 25
INNER_RADIUS = 5
DEPTH = 50
SEGMENT_COUNT = 128

ring = s3d.extrude("AnnularCylinder", s3d.circle(OUTER_RADIUS * 2), DEPTH)
s3d.hole(ring, INNER_RADIUS * 2)
s3d.at(ring, z=-DEPTH / 2)