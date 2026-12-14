import sand3d as s3d

OUTER_DIAMETER = 8.0
INNER_DIAMETER = 3.0
EXTRUSION_DEPTH = 1.0
OFFSET_DISTANCE = 25.0

ring = s3d.extrude("AnnularExtrusion", s3d.circle(OUTER_DIAMETER), EXTRUSION_DEPTH)
s3d.hole(ring, INNER_DIAMETER)
