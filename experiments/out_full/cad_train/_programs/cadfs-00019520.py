import sand3d as s3d

WIDTH = 80.0
HEIGHT = 70.0
DEPTH = 105.0
HOLE_RADIUS = 16.48
HOLE_DEPTH = 25.0

body = s3d.box("RectangularBody", WIDTH, HEIGHT, DEPTH)
s3d.hole(body, HOLE_RADIUS * 2, depth=HOLE_DEPTH, on=body.face("top"))