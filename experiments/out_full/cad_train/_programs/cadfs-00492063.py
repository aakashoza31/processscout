import sand3d as s3d

RADIUS = 40.58
DEPTH = 67.31
SEGMENT_COUNT = 96

part = s3d.extrude("ExtrudedCircle", s3d.circle(RADIUS * 2), DEPTH)
