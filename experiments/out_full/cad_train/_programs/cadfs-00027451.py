import sand3d as s3d

HALF_WIDTH = 3.0
HALF_LENGTH = 15.0
BODY_DEPTH = 14.0
HOLE_OFFSET = 10.75
HOLE_RADIUS = 1.55

body = s3d.box("ExtrudedBody", 2 * HALF_WIDTH, 2 * HALF_LENGTH, BODY_DEPTH)
s3d.hole(body, 2 * HOLE_RADIUS, on=[(0, HOLE_OFFSET), (0, -HOLE_OFFSET)])