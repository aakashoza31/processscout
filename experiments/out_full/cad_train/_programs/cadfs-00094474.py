import sand3d as s3d

WIDTH = 198.97
HEIGHT = 96.14
DEPTH = 126.16
BODY_CENTER_X = -6.12
BODY_CENTER_Y = -11.75
HOLE_X = -26.4
HOLE_Y = -11.32
HOLE_DIAMETER = 45.75
FILLET_RADIUS = 5.08

body = s3d.extrude("Part", s3d.rect(WIDTH, HEIGHT), DEPTH)
s3d.fillet(body, FILLET_RADIUS, edges="all")
s3d.hole(body, HOLE_DIAMETER, on=(HOLE_X - BODY_CENTER_X, HOLE_Y - BODY_CENTER_Y))