import sand3d as s3d

WIDTH = 250.0
HEIGHT = 144.0
THICKNESS = 18.0
HOLE_RADIUS = 0.5
HOLE_DEPTH = 1.0

body = s3d.box("Body", WIDTH, HEIGHT, THICKNESS)
s3d.hole(body, 2 * HOLE_RADIUS, depth=HOLE_DEPTH, on=s3d.Frame((0, -HEIGHT / 2, THICKNESS / 2), normal=(0, 1, 0)))
s3d.hole(body, 2 * HOLE_RADIUS, depth=HOLE_DEPTH, on=s3d.Frame((0, HEIGHT / 2, THICKNESS / 2), normal=(0, -1, 0)))