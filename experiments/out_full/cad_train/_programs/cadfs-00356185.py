import sand3d as s3d

OUTER_RADIUS = 12.5
INNER_RADIUS = 2.5
DEPTH = 5.0
SEGMENT_COUNT = 96

part = s3d.tube("AnnularExtrusion", 2 * OUTER_RADIUS, 2 * INNER_RADIUS, DEPTH)