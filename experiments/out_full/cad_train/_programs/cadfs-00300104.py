import sand3d as s3d

OUTER_RADIUS = 650
INNER_RADIUS = 647
EXTRUSION_DEPTH = 1530
SEGMENT_COUNT = 256

ring = s3d.extrude("AnnularExtrusion", s3d.circle(OUTER_RADIUS * 2), EXTRUSION_DEPTH)
s3d.hole(ring, INNER_RADIUS * 2)