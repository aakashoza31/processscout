import sand3d as s3d

LENGTH = 114.3
HEIGHT = 62.24
DEPTH = 76.2
WALL = 6.35
HOLE_RADIUS = 6.35
HOLE_X = 63.5
HOLE_Y = 25.4
HOLE_DEPTH = 25.4

body = s3d.box("Body", LENGTH, HEIGHT, DEPTH)
s3d.shell(body, WALL)
s3d.hole(body, 2 * HOLE_RADIUS, depth=HOLE_DEPTH, on=s3d.Frame((HOLE_X - LENGTH / 2, HOLE_Y - HEIGHT / 2, DEPTH)))