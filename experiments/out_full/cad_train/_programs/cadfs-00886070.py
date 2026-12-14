import sand3d as s3d

LENGTH = 125.0
WIDTH = 90.0
THICKNESS = 2.0
CORNER_RADIUS = 5.0
HOLE_X = 57.0
HOLE_Y = 39.5
HOLE_DIAMETER = 4.0

plate = s3d.extrude("Plate", s3d.rect(LENGTH, WIDTH, r=CORNER_RADIUS), THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_X * 2, HOLE_Y * 2))