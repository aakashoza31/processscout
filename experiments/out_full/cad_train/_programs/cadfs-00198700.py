import sand3d as s3d

X_LEFT = -20.07
X_RIGHT = 17.97
X_NOTCH_LOWER = 7.8
X_NOTCH_UPPER = 7.93
Y_BOTTOM = -4.77
Y_NOTCH = 1.73
Y_TOP = 8.23
EXTRUSION_DEPTH = 2.5

profile = s3d.poly([
    (X_LEFT, Y_BOTTOM),
    (X_RIGHT, Y_BOTTOM),
    (X_RIGHT, Y_NOTCH),
    (X_NOTCH_LOWER, Y_NOTCH),
    (X_NOTCH_UPPER, Y_TOP),
    (X_LEFT, Y_TOP),
])
part = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)
s3d.at(part, x=-(X_LEFT + X_RIGHT) / 2, y=-(Y_BOTTOM + Y_TOP) / 2)