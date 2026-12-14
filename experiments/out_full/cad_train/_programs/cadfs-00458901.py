import sand3d as s3d

X_LEFT = -48.96
X_INNER = -10.12
X_SHOULDER = 1.84
X_RIGHT = 40.68
Y_BOTTOM = 19.89
Y_LOWER_EDGE = 32.59
Y_SHOULDER = 52.64
Y_UPPER_EDGE = 65.34
Y_TOP = 116.14
DEPTH = 25.4

profile = s3d.poly([
    (X_LEFT, Y_BOTTOM),
    (X_SHOULDER, Y_BOTTOM),
    (X_RIGHT, Y_SHOULDER),
    (X_RIGHT, Y_TOP),
    (X_INNER, Y_TOP),
    (X_INNER, Y_UPPER_EDGE),
    (X_LEFT, Y_LOWER_EDGE),
])
part = s3d.extrude("ExtrudedProfile", profile, DEPTH)
s3d.transform(part, x=-(X_LEFT + X_RIGHT) / 2, y=-(Y_BOTTOM + Y_TOP) / 2, z=DEPTH)