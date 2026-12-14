import sand3d as s3d

INNER_RADIUS = 3.937
OUTER_RADIUS = 4.445
DEPTH = 12.7
SEGMENT_COUNT = 64

ring = s3d.extrude("AnnularExtrusion", s3d.circle(2 * OUTER_RADIUS), DEPTH)
s3d.hole(ring, 2 * INNER_RADIUS, depth=DEPTH)
