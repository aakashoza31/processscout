import sand3d as s3d

X_LEFT = -49.28
X_RIGHT = 39.62
X_RIGHT_INNER = 14.22
X_LEFT_INNER = -23.88
Y_BOTTOM = -48.61
Y_TOP = 27.59
Y_STEP_LOW = -11.39
Y_STEP_HIGH = 2.19
EXTRUSION_DEPTH = 25.4

profile = s3d.poly([
    (X_LEFT, Y_BOTTOM),
    (X_RIGHT, Y_BOTTOM),
    (X_RIGHT, Y_TOP),
    (X_RIGHT_INNER, Y_TOP),
    (X_RIGHT_INNER, Y_STEP_LOW),
    (X_LEFT_INNER, Y_STEP_LOW),
    (X_LEFT_INNER, Y_STEP_HIGH),
    (X_LEFT, Y_STEP_HIGH),
])
part = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)
s3d.at(part, x=(X_LEFT + X_RIGHT) / 2, y=(Y_BOTTOM + Y_TOP) / 2)