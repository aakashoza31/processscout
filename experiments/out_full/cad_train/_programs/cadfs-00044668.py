import sand3d as s3d

RADIUS = 8.89
DEPTH = 25.4
SEGMENT_COUNT = 64

s3d.extrude("ExtrudedCircle", s3d.circle(2 * RADIUS), DEPTH)