import sand3d as s3d

OUTER_RADIUS = 20.6375
INNER_RADIUS = 6.35
DEPTH = 22.225
SEGMENT_COUNT = 96

annulus = s3d.tube("ExtrudedAnnulus", 2 * OUTER_RADIUS, 2 * INNER_RADIUS, DEPTH)