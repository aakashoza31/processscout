import sand3d as s3d
OUTER_RADIUS = 33.02
INNER_RADIUS = 23.495
RING_DEPTH = 7.62
NOTCH_X_MIN = -3.45
NOTCH_X_MAX = 1.12
NOTCH_INNER_Y = -29.19
NOTCH_DEPTH = 5.08
ring = s3d.extrude("Ring", s3d.circle(OUTER_RADIUS * 2), RING_DEPTH)
s3d.hole(ring, INNER_RADIUS * 2)
notch = s3d.rect(NOTCH_X_MAX - NOTCH_X_MIN, OUTER_RADIUS - NOTCH_INNER_Y)
s3d.pocket(ring, notch, depth=NOTCH_DEPTH, on=s3d.Frame(((NOTCH_X_MIN + NOTCH_X_MAX) / 2, (NOTCH_INNER_Y - OUTER_RADIUS) / 2, RING_DEPTH)))