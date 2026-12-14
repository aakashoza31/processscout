import sand3d as s3d

OUTER_DIAMETER = 889.0
INNER_DIAMETER = 139.7
DEPTH = 12.7

ring = s3d.extrude("AnnularExtrusion", s3d.circle(OUTER_DIAMETER), DEPTH)
s3d.hole(ring, INNER_DIAMETER)
s3d.at(ring, z=-DEPTH / 2)