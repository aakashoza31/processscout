import sand3d as s3d

THICKNESS = 2.38
SMALL_HOLE_RADIUS = 1.2446
LARGE_HOLE_RADIUS = 4.7625
MEDIUM_HOLE_RADIUS = 3.57
TOP_HOLE_RADIUS = 2.78
X_LEFT = -44.67
X_RIGHT = 282.36
TOP_Y = 19.05
RIGHT_SHOULDER_X = 206.16
LOWER_Y = -47.625
NOTCH_TOP_Y = -15.875
RIGHT_NOTCH_LEFT = 183.93
RIGHT_NOTCH_RIGHT = 164.88
LEFT_NOTCH_LEFT = 75.98
LEFT_NOTCH_RIGHT = 56.93
LEFT_SHOULDER_X = 44.23
DIAGONAL_X = -14.5
DIAGONAL_Y = -33.4

OUTLINE = [(X_LEFT, TOP_Y), (X_RIGHT, TOP_Y), (X_RIGHT, 0), (RIGHT_SHOULDER_X, LOWER_Y), (RIGHT_NOTCH_LEFT, LOWER_Y), (RIGHT_NOTCH_LEFT, NOTCH_TOP_Y), (RIGHT_NOTCH_RIGHT, NOTCH_TOP_Y), (RIGHT_NOTCH_RIGHT, LOWER_Y), (LEFT_NOTCH_LEFT, LOWER_Y), (LEFT_NOTCH_LEFT, NOTCH_TOP_Y), (LEFT_NOTCH_RIGHT, NOTCH_TOP_Y), (LEFT_NOTCH_RIGHT, LOWER_Y), (LEFT_SHOULDER_X, LOWER_Y), (DIAGONAL_X, DIAGONAL_Y), (X_LEFT, 0)]
plate = s3d.extrude("Plate", s3d.poly(OUTLINE), THICKNESS)
# Measured through-hole centres in plate coordinates, rounded to 0.01 mm.
s3d.hole(plate, 2 * SMALL_HOLE_RADIUS, on=(-38.32, 11.11))
s3d.hole(plate, 2 * SMALL_HOLE_RADIUS, on=(-38.32, 3.18))
s3d.hole(plate, 2 * SMALL_HOLE_RADIUS, on=(-31.97, 7.14))
s3d.hole(plate, 2 * SMALL_HOLE_RADIUS, on=(-12.34, -17.54))
s3d.hole(plate, 2 * SMALL_HOLE_RADIUS, on=(5.07, -18.87))
s3d.hole(plate, 2 * SMALL_HOLE_RADIUS, on=(22.48, -20.19))
s3d.hole(plate, 2 * SMALL_HOLE_RADIUS, on=(-11.02, -0.13))
s3d.hole(plate, 2 * SMALL_HOLE_RADIUS, on=(23.80, -2.78))
s3d.hole(plate, 2 * SMALL_HOLE_RADIUS, on=(95.03, -17.87))
s3d.hole(plate, 2 * SMALL_HOLE_RADIUS, on=(95.03, -28.98))
s3d.hole(plate, 2 * SMALL_HOLE_RADIUS, on=(95.03, -40.09))
s3d.hole(plate, 2 * SMALL_HOLE_RADIUS, on=(269.66, 7.14))
s3d.hole(plate, 2 * SMALL_HOLE_RADIUS, on=(276.01, 11.11))
s3d.hole(plate, 2 * SMALL_HOLE_RADIUS, on=(276.01, 3.18))
s3d.hole(plate, 2 * LARGE_HOLE_RADIUS, on=(74.40, 12.70))
s3d.hole(plate, 2 * MEDIUM_HOLE_RADIUS, on=(6.39, -1.45))
s3d.hole(plate, 2 * TOP_HOLE_RADIUS, on=(-2.29, 11.94))
s3d.at(plate, x=-(X_LEFT + X_RIGHT) / 2, y=-(TOP_Y + LOWER_Y) / 2)
