import sand3d as s3d

HALF_WIDTH = 50.8
LEFT_X = -44.78
RIGHT_X = 56.82
TOP_Y = 50.8
BOTTOM_Y = -50.8
DIAGONAL_X = -6.65
DIAGONAL_END_Y = 10.4
THICKNESS = 5.207
HOLE_RADIUS = 10.16
HOLE_X = 33.96
HOLE_Y = -15.91
CORNER_RADIUS = 5.08

plate = s3d.extrude("Plate", s3d.poly([(LEFT_X, BOTTOM_Y), (RIGHT_X, BOTTOM_Y), (RIGHT_X, DIAGONAL_END_Y), (DIAGONAL_X, TOP_Y)]), THICKNESS)
s3d.fillet(plate, CORNER_RADIUS, edges="side")
s3d.hole(plate, HOLE_RADIUS * 2, on=(HOLE_X, HOLE_Y))
s3d.transform(plate, x=-(LEFT_X + RIGHT_X) / 2, y=-(TOP_Y + BOTTOM_Y) / 2)