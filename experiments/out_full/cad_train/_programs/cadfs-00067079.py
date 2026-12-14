import sand3d as s3d

LENGTH = 157.78
HEIGHT = 136.94
DEPTH = 125.11
HOLE_RADIUS = 13.52
HOLE_X = 87.6
HOLE_Y = -77.41

body = s3d.box("Body", LENGTH, HEIGHT, DEPTH)
s3d.hole(body, 2 * HOLE_RADIUS, on=(HOLE_X - LENGTH / 2, HOLE_Y + HEIGHT / 2), depth=DEPTH)