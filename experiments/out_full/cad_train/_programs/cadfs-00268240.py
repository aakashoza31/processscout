import sand3d as s3d

OUTER_RADIUS = 43.815
INNER_RADIUS = 41.275
DEPTH = 7.62
SEGMENT_COUNT = 128

ring = s3d.extrude("AnnularExtrusion", s3d.circle(2 * OUTER_RADIUS), DEPTH)
s3d.hole(ring, 2 * INNER_RADIUS)
