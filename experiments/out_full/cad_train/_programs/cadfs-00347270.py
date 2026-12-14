import sand3d as s3d

BODY_WIDTH = 250.0
BODY_DEPTH = 300.0
BODY_HEIGHT = 110.0
HOLE_X = 60.0
HOLE_Z = 29.97
HOLE_RADIUS = 25.0

body = s3d.box("Body", BODY_WIDTH, BODY_DEPTH, BODY_HEIGHT)
s3d.hole(body, HOLE_RADIUS * 2, on=s3d.Frame((HOLE_X, 0, HOLE_Z), normal=(0, 1, 0)))