import sand3d as s3d

X_LEFT = -14.71
X_TAB_RIGHT = -3.71
X_TAB_LEFT = -4.71
X_DIAGONAL_TOP = -2.71
X_RIGHT = 31.29
Y_BOTTOM = -5.24
Y_TAB_BOTTOM = -20.24
Y_LEFT_TOP = 14.76
Y_TOP = 24.76
OFFSET = 25
DEPTH = 20

profile = s3d.poly([
    (X_LEFT, Y_BOTTOM),
    (X_LEFT, Y_LEFT_TOP),
    (X_DIAGONAL_TOP, Y_TOP),
    (X_RIGHT, Y_TOP),
    (X_RIGHT, Y_BOTTOM),
    (X_TAB_RIGHT, Y_BOTTOM),
    (X_TAB_RIGHT, Y_TAB_BOTTOM),
    (X_TAB_LEFT, Y_TAB_BOTTOM),
    (X_TAB_LEFT, Y_BOTTOM),
])
part = s3d.extrude("ExtrudedProfile", profile, DEPTH)
s3d.at(part, x=-(X_LEFT + X_RIGHT) / 2, y=-(Y_TAB_BOTTOM + Y_TOP) / 2)