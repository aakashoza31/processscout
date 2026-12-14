import sand3d as s3d

OUTER_RADIUS = 76.2
INNER_RADIUS = 6.35
DEPTH = 6.35
SEGMENT_COUNT = 128

ring = s3d.extrude("AnnularExtrusion", s3d.circle(OUTER_RADIUS * 2), DEPTH)
s3d.hole(ring, INNER_RADIUS * 2)
