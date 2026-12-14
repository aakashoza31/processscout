import sand3d as s3d

X_LEFT = -55.24
X_INNER = -32.89
X_RIGHT = 95.13
X_FAR_RIGHT = 117.48
Y_TOP = 66.17
Y_UPPER_STEP = 25.03
Y_LOWER_STEP = 2.67
Y_BOTTOM = -16.12
EXTRUSION_OFFSET = 25.4
EXTRUSION_DEPTH = 64.008

profile = s3d.poly([
    (X_LEFT, Y_TOP),
    (X_LEFT, Y_LOWER_STEP),
    (X_RIGHT, Y_LOWER_STEP),
    (X_RIGHT, Y_BOTTOM),
    (X_FAR_RIGHT, Y_BOTTOM),
    (X_FAR_RIGHT, Y_UPPER_STEP),
    (X_INNER, Y_UPPER_STEP),
    (X_INNER, Y_TOP),
])
part = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)
s3d.at(part, x=-(X_LEFT + X_FAR_RIGHT) / 2, y=-(Y_BOTTOM + Y_TOP) / 2)