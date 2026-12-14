import sand3d as s3d

INNER_RADIUS = 75
OUTER_RADIUS = 75.55
DEPTH = 10
SEGMENT_COUNT = 96

part = s3d.extrude("ExtrudedCircle", s3d.polygon(SEGMENT_COUNT, INNER_RADIUS * 2), DEPTH)
