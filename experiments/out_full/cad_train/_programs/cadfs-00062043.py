import sand3d as s3d

RADIUS = 6.35
DEPTH = 2.54
SEGMENT_COUNT = 64

cylinder = s3d.extrude("ExtrudedCircle", s3d.polygon(SEGMENT_COUNT, 2 * RADIUS), DEPTH)