import sand3d as s3d

OUTER_DIAMETER = 75.0
INNER_DIAMETER = 45.0
DEPTH = 16.0

ring = s3d.extrude("AnnularExtrusion", s3d.circle(OUTER_DIAMETER), DEPTH)
s3d.hole(ring, INNER_DIAMETER)