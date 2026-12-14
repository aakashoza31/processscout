import sand3d as s3d

WIDTH = 21.08
HEIGHT = 14.23
DEPTH = 25.4
HOLE_DIAMETER = 6.35
HOLE_X = 10.69
HOLE_Y = 10.26

body = s3d.box("Body", WIDTH, HEIGHT, DEPTH)
s3d.hole(body, HOLE_DIAMETER, on=(HOLE_X - WIDTH / 2, HOLE_Y - HEIGHT / 2))