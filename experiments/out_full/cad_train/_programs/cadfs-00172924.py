import sand3d as s3d

INNER_RADIUS = 76.2
OUTER_RADIUS = 101.6
DEPTH = 203.2
SEGMENT_COUNT = 128

annulus = s3d.extrude("AnnularExtrusion", s3d.circle(2 * OUTER_RADIUS), DEPTH)
s3d.hole(annulus, 2 * INNER_RADIUS)
