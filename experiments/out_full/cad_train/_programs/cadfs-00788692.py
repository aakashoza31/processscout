import sand3d as s3d

OUTER_RADIUS = 50
BODY_HEIGHT = 150
PLANE_OFFSET = 25
HOLE_RADIUS = 35
HOLE_DEPTH = 1

body = s3d.cylinder("Body", OUTER_RADIUS * 2, BODY_HEIGHT)
s3d.hole(body, HOLE_RADIUS * 2, depth=HOLE_DEPTH)