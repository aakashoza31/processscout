import sand3d as s3d

X_LEFT = -52.42
X_RIGHT = -4.49
X_INNER = -18.43
X_UPPER_LEFT = -41.53
Y_LEFT_TOP = -16.52
Y_BOTTOM = -28.93
Y_RIGHT_STEP = -17.85
Y_INNER_TOP = 4.68
Y_UPPER_LEFT_BOTTOM = -16.14
DEPTH = 50.8

profile = s3d.poly([
    (X_LEFT, Y_LEFT_TOP),
    (X_LEFT, Y_BOTTOM),
    (X_RIGHT, Y_BOTTOM),
    (X_RIGHT, Y_RIGHT_STEP),
    (X_INNER, Y_RIGHT_STEP),
    (X_INNER, Y_INNER_TOP),
    (X_UPPER_LEFT, Y_INNER_TOP),
    (X_UPPER_LEFT, Y_UPPER_LEFT_BOTTOM),
])
part = s3d.extrude("ExtrudedProfile", profile, DEPTH, both=True)
s3d.at(part, x=-(X_LEFT + X_RIGHT) / 2, y=-(Y_BOTTOM + Y_INNER_TOP) / 2, z=DEPTH / 2)