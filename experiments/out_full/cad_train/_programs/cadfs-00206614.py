import sand3d as s3d

X_A = -36.0
Y_A = 13.66
X_B = -21.86
Y_B = 44.95
X_C = 0
Y_C = 0
X_D = -35.81
Y_D = 0
EXTRUSION_DEPTH = 50.8

X_SPAN = X_C - X_A
Y_SPAN = Y_B - Y_C

# The source outline translated by half its bounding spans to centre the footprint.
PROFILE_POINTS = [
    (X_A + X_SPAN / 2, Y_A - Y_SPAN / 2),
    (X_B + X_SPAN / 2, Y_B - Y_SPAN / 2),
    (X_C + X_SPAN / 2, Y_C - Y_SPAN / 2),
    (X_D + X_SPAN / 2, Y_D - Y_SPAN / 2),
]
profile = s3d.poly(PROFILE_POINTS)
part = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)
