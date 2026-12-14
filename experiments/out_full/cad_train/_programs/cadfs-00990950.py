import sand3d as s3d

OUTER_SIDE = 30.0
BODY_HEIGHT = 35.0
HOLE_RADIUS = 2.5
CLEARANCE = 2.0

body = s3d.box("Body", OUTER_SIDE, OUTER_SIDE, BODY_HEIGHT)
s3d.hole(body, 2 * HOLE_RADIUS)
