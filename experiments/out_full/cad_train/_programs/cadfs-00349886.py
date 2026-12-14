import sand3d as s3d

RADIUS = 2.15
DEPTH = 200.0
SEGMENT_COUNT = 96

rod = s3d.extrude("ExtrudedCircle", s3d.circle(2 * RADIUS), DEPTH)