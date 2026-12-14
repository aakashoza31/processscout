import sand3d as s3d

HALF_WIDTH = 76.2
HALF_DEPTH = 50.8
LOFT_HEIGHT = 50.8
TOP_RADIUS = 25.4
SEGMENT_COUNT = 64

base = s3d.rect(HALF_WIDTH * 2, HALF_DEPTH * 2)
top = s3d.at(s3d.circle(TOP_RADIUS * 2), z=LOFT_HEIGHT)
solid = s3d.loft("LoftedSolid", base, top)