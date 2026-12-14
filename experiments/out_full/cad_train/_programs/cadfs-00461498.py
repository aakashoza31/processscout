import sand3d as s3d

HALF_WIDTH = 34.925
HALF_HEIGHT = 22.225
THICKNESS = 6.35
HOLE_X = 15.875
HOLE_Y = 0.0
HOLE_DIAMETER = 2 * 10.32

plate = s3d.extrude("Plate", s3d.rect(2 * HALF_WIDTH, 2 * HALF_HEIGHT), THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=(HOLE_X, HOLE_Y))