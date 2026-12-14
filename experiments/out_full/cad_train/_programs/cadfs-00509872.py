import sand3d as s3d

INNER_RADIUS = 2.35
OUTER_RADIUS = 51.75
OUTER_CENTER_X = 27.86
OUTER_CENTER_Y = 21.63
DEPTH = 25.4

ring = s3d.extrude("ExtrudedCircleSketch", s3d.circle(2 * OUTER_RADIUS), DEPTH)
s3d.hole(ring, 2 * INNER_RADIUS, on=(-OUTER_CENTER_X, -OUTER_CENTER_Y))
