import sand3d as s3d

SQUARE_SIDE = 100.0
THICKNESS = 52.0
HOLE_RADIUS = 9.1
HOLE_X = -17.9
HOLE_Y = -25.72

plate = s3d.box("ExtrudedSquare", SQUARE_SIDE, SQUARE_SIDE, THICKNESS)
s3d.hole(plate, 2 * HOLE_RADIUS, on=(HOLE_X, HOLE_Y))