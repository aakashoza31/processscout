import sand3d as s3d

PLATE_LENGTH = 60.0
PLATE_HEIGHT = 26.8
PLATE_THICKNESS = 2.8
SMALL_HOLE_DIAMETER = 3.5
LARGE_HOLE_DIAMETER = 12.0

plate = s3d.box("PerforatedPlate", PLATE_LENGTH, PLATE_HEIGHT, PLATE_THICKNESS)
# The following are the source sketch's irregular small-hole centres, rounded to 0.01 mm.
s3d.hole(plate, SMALL_HOLE_DIAMETER, on=(-19.41, 9.14))
s3d.hole(plate, SMALL_HOLE_DIAMETER, on=(-21.09, 3.17))
s3d.hole(plate, SMALL_HOLE_DIAMETER, on=(-16.98, 5.23))
s3d.hole(plate, SMALL_HOLE_DIAMETER, on=(-16.84, 0.77))
s3d.hole(plate, SMALL_HOLE_DIAMETER, on=(-20.61, -2.60))
s3d.hole(plate, SMALL_HOLE_DIAMETER, on=(-16.06, -4.09))
s3d.hole(plate, SMALL_HOLE_DIAMETER, on=(-13.62, 8.93))
s3d.hole(plate, SMALL_HOLE_DIAMETER, on=(-12.68, 2.81))
s3d.hole(plate, SMALL_HOLE_DIAMETER, on=(-11.90, -2.52))
s3d.hole(plate, SMALL_HOLE_DIAMETER, on=(-12.68, -6.92))
s3d.hole(plate, SMALL_HOLE_DIAMETER, on=(-20.84, -6.92))
s3d.hole(plate, SMALL_HOLE_DIAMETER, on=(-16.76, -9.27))
s3d.hole(plate, SMALL_HOLE_DIAMETER, on=(-10.05, 6.10))
s3d.hole(plate, SMALL_HOLE_DIAMETER, on=(-24.80, 0.0))
s3d.hole(plate, SMALL_HOLE_DIAMETER, on=(-24.11, 6.15))
s3d.hole(plate, SMALL_HOLE_DIAMETER, on=(-7.51, -5.21))
s3d.hole(plate, LARGE_HOLE_DIAMETER, on=(16.04, 0.0))