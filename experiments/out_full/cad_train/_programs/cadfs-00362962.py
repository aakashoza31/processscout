import sand3d as s3d

PLATE_RADIUS = 27.051
PLATE_DEPTH = 3.175
CENTER_HOLE_DIAMETER = 8.382
OUTER_HOLE_DIAMETER = 2.9464
OUTER_X = 12.573
OUTER_Y = 21.7678
INNER_HOLE_DIAMETER = 2.1844

plate = s3d.cylinder("Plate", 2 * PLATE_RADIUS, PLATE_DEPTH)
s3d.hole(plate, CENTER_HOLE_DIAMETER)
# Eight symmetric outer mounting-hole sketch coordinates, in millimetres.
OUTER_HOLE_POINTS = [(12.57, 21.77), (21.77, 12.57), (-21.77, 12.57), (-12.57, 21.77), (-12.57, -21.77), (-21.77, -12.57), (21.77, -12.57), (12.57, -21.77)]
s3d.hole(plate, OUTER_HOLE_DIAMETER, on=OUTER_HOLE_POINTS)
# Six inner sketch coordinates, in millimetres, rounded to 0.01.
INNER_HOLE_POINTS = [(8.13, -4.70), (8.14, 4.70), (0.01, 9.39), (-8.14, 4.70), (-8.13, -4.69), (0.00, -9.40)]
s3d.hole(plate, INNER_HOLE_DIAMETER, on=INNER_HOLE_POINTS)