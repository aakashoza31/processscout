import sand3d as s3d

OUTER_HALF_WIDTH = 50
CORNER_TANGENT = 30
CORNER_RADIUS = OUTER_HALF_WIDTH - CORNER_TANGENT
HOLE_RADIUS = 25
DEPTH = 100

body = s3d.extrude("Rounded square block", s3d.rect(2 * OUTER_HALF_WIDTH, 2 * OUTER_HALF_WIDTH, r=CORNER_RADIUS), DEPTH, both=True)
s3d.hole(body, 2 * HOLE_RADIUS, depth=DEPTH)