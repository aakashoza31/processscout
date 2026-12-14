import sand3d as s3d

OUTER_RADIUS = 27.051
CENTER_HOLE_RADIUS = 6.35
THICKNESS = 0.381
LARGE_HOLE_DIAMETER = 2.9464
SMALL_HOLE_DIAMETER = 2.1844

# Measured XY centers of the eight large holes, rounded to 0.01 mm.
LARGE_HOLE_CENTERS = [(-21.77, 12.57), (-12.57, 21.77), (12.57, 21.77), (21.77, 12.57), (21.77, -12.57), (12.57, -21.77), (-12.57, -21.77), (-21.77, -12.57)]
# Measured XY centers of the seven small holes, rounded to 0.01 mm.
SMALL_HOLE_CENTERS = [(0, -9.40), (8.13, -4.70), (-8.14, 4.70), (0.01, 9.39), (8.14, 4.70), (-8.13, -4.69), (0, 0)]

plate = s3d.cylinder("Perforated plate", OUTER_RADIUS * 2, THICKNESS)
s3d.hole(plate, CENTER_HOLE_RADIUS * 2)
s3d.hole(plate, LARGE_HOLE_DIAMETER, on=LARGE_HOLE_CENTERS)
s3d.hole(plate, SMALL_HOLE_DIAMETER, on=SMALL_HOLE_CENTERS)