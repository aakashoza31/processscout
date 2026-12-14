import sand3d as s3d

PLATE_WIDTH = 228.6
PLATE_HEIGHT = 152.4
DEPTH = 6.35
HOLE_X = 8.72
HOLE_Y = 45.54
HOLE_DIAMETER = 6.35

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), DEPTH)
s3d.hole(plate, HOLE_DIAMETER, on=(HOLE_X, HOLE_Y))