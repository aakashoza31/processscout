import sand3d as s3d

BODY_RADIUS = 8.575
BODY_DEPTH = 26.5
HOLE_DIAMETER = 3.5
HOLE_OFFSET = 5.4

body = s3d.cylinder("Body", BODY_RADIUS * 2, BODY_DEPTH)
s3d.hole(body, HOLE_DIAMETER, on=s3d.ring(4, HOLE_OFFSET, start=0))