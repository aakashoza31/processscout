import sand3d as s3d

OUTER_DIAMETER = 50.8
INNER_DIAMETER = 47.625
HEIGHT = 1828.8

ring = s3d.extrude("AnnularExtrusion", s3d.circle(OUTER_DIAMETER), HEIGHT)
s3d.hole(ring, INNER_DIAMETER)