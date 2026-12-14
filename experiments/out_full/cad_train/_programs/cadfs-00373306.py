import sand3d as s3d

X_LEFT = -97.61
X_STEP = -59.51
X_RIGHT = 42.09
Y_BOTTOM = -6.34
Y_STEP = 31.76
Y_TOP = 57.16
DEPTH = 38.1

profile = s3d.poly([
    (X_LEFT, Y_TOP),
    (X_LEFT, Y_BOTTOM),
    (X_RIGHT, Y_BOTTOM),
    (X_RIGHT, Y_STEP),
    (X_STEP, Y_STEP),
    (X_STEP, Y_TOP),
])
part = s3d.extrude("ExtrudedProfile", profile, DEPTH)
s3d.at(part, x=-(X_LEFT + X_RIGHT) / 2, y=-(Y_BOTTOM + Y_TOP) / 2)