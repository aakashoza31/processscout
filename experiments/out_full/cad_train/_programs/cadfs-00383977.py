import sand3d as s3d

HALF_LENGTH = 38.53
HALF_WIDTH = 23.79
INNER_RADIUS = 14.32
RING_WIDTH = 8.0
OUTER_RADIUS = INNER_RADIUS + RING_WIDTH
BASE_DEPTH = 25.0
RING_DEPTH = 45.0

base = s3d.box("Base", 2 * HALF_LENGTH, 2 * HALF_WIDTH, BASE_DEPTH)
ring = s3d.extrude("Ring", s3d.circle(2 * OUTER_RADIUS), RING_DEPTH)
s3d.join(base, ring)
s3d.hole(base, 2 * INNER_RADIUS, depth=RING_DEPTH - BASE_DEPTH, on=base.face("top"))