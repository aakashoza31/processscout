import sand3d as s3d

RADIUS = 0.508
DEPTH = 7.62
SEGMENT_COUNT = 64
BASE_HEIGHT = 0.0
CENTER_HEIGHT = BASE_HEIGHT + DEPTH / 2

cylinder = s3d.cylinder("ExtrudedCircle", 2 * RADIUS, DEPTH)
