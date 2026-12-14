import sand3d as s3d

X_MIN = -42.23
X_MAX = 547.77
Y_MIN = -24.89
Y_MAX = 497.11
PLATE_DEPTH = 10.0
POCKET_DEPTH = 2.0
POCKET_RADII = [68.02, 134.54, 64.88, 83.57]

plate = s3d.box("Plate", X_MAX - X_MIN, Y_MAX - Y_MIN, PLATE_DEPTH)
# Pocket centres in millimetres, translated to the centred plate datum and rounded to 0.01.
POCKET_CENTRES = [(-197.23, 108.94), (117.47, 108.94), (109.21, -137.19), (-171.86, -120.60)]
s3d.pocket(plate, s3d.circle(2 * POCKET_RADII[0]), depth=POCKET_DEPTH, on=s3d.Frame((POCKET_CENTRES[0][0], POCKET_CENTRES[0][1], PLATE_DEPTH)))
s3d.pocket(plate, s3d.circle(2 * POCKET_RADII[1]), depth=POCKET_DEPTH, on=s3d.Frame((POCKET_CENTRES[1][0], POCKET_CENTRES[1][1], PLATE_DEPTH)))
s3d.pocket(plate, s3d.circle(2 * POCKET_RADII[2]), depth=POCKET_DEPTH, on=s3d.Frame((POCKET_CENTRES[2][0], POCKET_CENTRES[2][1], PLATE_DEPTH)))
s3d.pocket(plate, s3d.circle(2 * POCKET_RADII[3]), depth=POCKET_DEPTH, on=s3d.Frame((POCKET_CENTRES[3][0], POCKET_CENTRES[3][1], PLATE_DEPTH)))