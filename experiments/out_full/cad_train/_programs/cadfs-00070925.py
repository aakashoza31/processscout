import sand3d as s3d

HALF_WIDTH = 18.0
HALF_HEIGHT = 20.41
INNER_HALF_WIDTH = 14.5
INNER_HALF_HEIGHT = 16.91
THICKNESS = 1.5
EDGE_RADIUS = 0.4
OUTER_EXPONENT = 3.5
INNER_EXPONENT = 4.0

outer = s3d.superellipse(2 * HALF_WIDTH, 2 * HALF_HEIGHT, n=OUTER_EXPONENT)
inner = s3d.superellipse(2 * INNER_HALF_WIDTH, 2 * INNER_HALF_HEIGHT, n=INNER_EXPONENT)
frame = s3d.extrude("Frame", outer, THICKNESS)
s3d.cut(frame, s3d.extrude("opening", inner, THICKNESS))
s3d.fillet(frame, EDGE_RADIUS, edges="all")