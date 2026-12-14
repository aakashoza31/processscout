import sand3d as s3d

WIDTH = 88.9
HEIGHT = 95.35
BODY_DEPTH = 127.0
HOLE_DIAMETER = 85.42
CUT_DEPTH = 25.4

body = s3d.box("Body", WIDTH, HEIGHT, BODY_DEPTH)
s3d.hole(body, HOLE_DIAMETER, depth=CUT_DEPTH, on=s3d.Frame((0, -HEIGHT / 2, 57.29 - 25.4)).turn(rx=90))