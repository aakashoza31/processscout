import sand3d as s3d
PLATE_X_MIN = -153.3906
PLATE_X_MAX = 87.9094
PLATE_Y_MIN = -50.66
PLATE_Y_MAX = 101.74
PLATE_THICKNESS = 2.54
CIRCLE_RADIUS = 25.4
# Rectangular opening bounds (millimetres), rounded to 0.01 from the source coordinates.
RECTANGULAR_OPENINGS = [(75.54, -136.09, -16.56, -24.21), (75.54, -136.09, -33.64, -40.57), (75.54, 33.04, 0.0, 9.02), (75.54, 35.42, 26.81, 34.46), (-99.03, -137.02, -5.61, 0.0), (-101.04, -137.70, 17.28, 25.23), (72.53, -137.70, 48.90, 57.14), (-133.71, 72.21, 71.35, 78.78), (-129.20, 61.95, 86.44, 96.20)]
PLATE = s3d.box("PerforatedPlate", PLATE_X_MAX - PLATE_X_MIN, PLATE_Y_MAX - PLATE_Y_MIN, PLATE_THICKNESS)
for X_MIN, X_MAX, Y_MIN, Y_MAX in RECTANGULAR_OPENINGS:
    s3d.pocket(PLATE, s3d.rect(abs(X_MAX - X_MIN), abs(Y_MAX - Y_MIN)), depth=PLATE_THICKNESS, on=s3d.Frame(((X_MIN + X_MAX) / 2 - (PLATE_X_MIN + PLATE_X_MAX) / 2, (Y_MIN + Y_MAX) / 2 - (PLATE_Y_MIN + PLATE_Y_MAX) / 2, PLATE_THICKNESS)))
s3d.hole(PLATE, CIRCLE_RADIUS * 2, on=[s3d.Frame((-67.95 - (PLATE_X_MIN + PLATE_X_MAX) / 2, 11.90 - (PLATE_Y_MIN + PLATE_Y_MAX) / 2, PLATE_THICKNESS)), s3d.Frame((0.0 - (PLATE_X_MIN + PLATE_X_MAX) / 2, 11.90 - (PLATE_Y_MIN + PLATE_Y_MAX) / 2, PLATE_THICKNESS))])