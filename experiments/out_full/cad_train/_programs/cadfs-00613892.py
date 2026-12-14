import sand3d as s3d

X_LEFT = -33.55
X_INNER_LOWER = -18.55
X_INNER_UPPER = -5.32
X_RIGHT = 29.79
Y_BOTTOM = -25.47
Y_LOWER_STEP = -15.4
Y_MID = -8.2
Y_TOP = 5.32
EXTRUSION_DEPTH = 25.0

profile = s3d.poly([
    (X_LEFT, Y_BOTTOM),
    (X_INNER_LOWER, Y_BOTTOM),
    (X_INNER_LOWER, Y_LOWER_STEP),
    (0.0, Y_LOWER_STEP),
    (0.0, Y_BOTTOM),
    (X_RIGHT, Y_BOTTOM),
    (X_RIGHT, Y_MID),
    (0.0, Y_MID),
    (0.0, 0.0),
    (X_INNER_UPPER, Y_TOP),
    (X_LEFT, Y_TOP),
])
part = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)
s3d.at(part, x=(X_LEFT + X_RIGHT) / 2, y=(Y_BOTTOM + Y_TOP) / 2)