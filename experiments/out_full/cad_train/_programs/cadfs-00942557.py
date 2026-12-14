import sand3d as s3d

OUTER_DIAMETER = 127.0
INNER_DIAMETER = 13.27
EXTRUSION_DEPTH = 127.0
EXTRUSION_OFFSET = 25.4

ring = s3d.extrude("AnnularExtrusion", s3d.circle(OUTER_DIAMETER), EXTRUSION_DEPTH)
s3d.hole(ring, INNER_DIAMETER)
s3d.at(ring, z=0)
