import sand3d as s3d

OUTER_DIAMETER = 8
INNER_DIAMETER = 5
DEPTH = 7

ring = s3d.extrude("AnnularExtrusion", s3d.circle(OUTER_DIAMETER), DEPTH)
s3d.hole(ring, INNER_DIAMETER)
