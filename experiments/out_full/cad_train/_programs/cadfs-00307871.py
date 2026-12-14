import sand3d as s3d

X_LEFT = -43.83
X_RIGHT = 45.07
X_NOTCH_RIGHT = 19.67
X_NOTCH_LEFT = -18.43
Y_BOTTOM = -36.96
Y_TOP = 39.24
Y_NOTCH_BOTTOM = -9.52
Y_LEFT_STEP = 13.84
EXTRUSION_DEPTH = 50.8

profile = [
    (X_LEFT, Y_BOTTOM),
    (X_RIGHT, Y_BOTTOM),
    (X_RIGHT, Y_TOP),
    (X_NOTCH_RIGHT, Y_TOP),
    (X_NOTCH_RIGHT, Y_NOTCH_BOTTOM),
    (X_NOTCH_LEFT, Y_NOTCH_BOTTOM),
    (X_NOTCH_LEFT, Y_LEFT_STEP),
    (X_LEFT, Y_LEFT_STEP),
]
plate = s3d.extrude("ExtrudedProfile", s3d.poly(profile), EXTRUSION_DEPTH)
s3d.at(plate, x=-(X_LEFT + X_RIGHT) / 2, y=-(Y_BOTTOM + Y_TOP) / 2)