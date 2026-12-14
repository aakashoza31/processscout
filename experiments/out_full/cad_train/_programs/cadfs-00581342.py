import sand3d as s3d

RADIUS = 9.5
CYLINDER_DEPTH = 14.0
SQUARE_SIDE = 5.25
HOLE_DEPTH = 10.0
CIRCLE_SEGMENTS = 64

body = s3d.cylinder("Cylinder with square recess", RADIUS * 2, CYLINDER_DEPTH)
s3d.pocket(body, s3d.rect(SQUARE_SIDE, SQUARE_SIDE), depth=HOLE_DEPTH)
