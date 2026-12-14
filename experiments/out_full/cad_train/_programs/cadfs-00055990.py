import sand3d as s3d

OUTER_DIAMETER = 100
HOLE_DIAMETER = 82
EXTRUSION_DEPTH = 8

ring = s3d.extrude("AnnularExtrusion", s3d.circle(OUTER_DIAMETER), EXTRUSION_DEPTH)
s3d.hole(ring, HOLE_DIAMETER)