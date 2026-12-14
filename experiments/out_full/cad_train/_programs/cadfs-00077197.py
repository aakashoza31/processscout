import sand3d as s3d

RADIUS = 2.05
DEPTH = 0.5
SEGMENT_COUNT = 64

part = s3d.extrude("ExtrudedCircle", s3d.polygon(SEGMENT_COUNT, 2 * RADIUS), DEPTH)