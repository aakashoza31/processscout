import sand3d as s3d

RADIUS = 37.75
DEPTH = 2.5
SEGMENT_COUNT = 128

disc = s3d.extrude("ExtrudedCircle", s3d.circle(2 * RADIUS), DEPTH)
