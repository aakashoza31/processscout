import sand3d as s3d

OUTER_RADIUS = 50.8
THICKNESS = 1.5875
SQUARE_HALF_SIDE = 3.175
SQUARE_SIDE = 2 * SQUARE_HALF_SIDE

plate = s3d.cylinder("Plate", 2 * OUTER_RADIUS, THICKNESS)
s3d.cut(plate, s3d.box("SquareCutter", SQUARE_SIDE, SQUARE_SIDE, 2 * THICKNESS))