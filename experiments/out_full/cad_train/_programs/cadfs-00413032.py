import sand3d as s3d

BODY_RADIUS = 4.7625
BODY_LENGTH = 38.1
HOLE_RADIUS = 1.5875
HOLE_OFFSET = -3.175
HOLE_DEPTH = 25.4

body = s3d.cylinder("Body", BODY_RADIUS * 2, BODY_LENGTH)
s3d.hole(body, HOLE_RADIUS * 2, on=(0, HOLE_OFFSET), depth=HOLE_DEPTH)
