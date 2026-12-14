import sand3d as s3d

LEFT_X = -12.04
RIGHT_X = 8.32
BOTTOM_Y = -6.17
TOP_Y = 9.83
PLATE_THICKNESS = 5.0
HOLE_RADIUS = 2.5

plate = s3d.extrude("Plate", s3d.rect(RIGHT_X - LEFT_X, TOP_Y - BOTTOM_Y), PLATE_THICKNESS)
s3d.hole(plate, 2 * HOLE_RADIUS, on=[(-5.89, -3.66), (5.84, 4.44)])