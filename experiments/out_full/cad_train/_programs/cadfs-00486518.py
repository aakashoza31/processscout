import sand3d as s3d

X_LEFT = -641.52
X_RIGHT = 463.48
X_TAB_LEFT = -721.52
Y_BOTTOM = -421.73
Y_TOP = 1109.27
Y_TAB_BOTTOM = -271.23
Y_TAB_TOP = 958.77
OFFSET_DISTANCE = 25
THICKNESS = 8

profile = s3d.poly([
    (X_LEFT, Y_BOTTOM),
    (X_RIGHT, Y_BOTTOM),
    (X_RIGHT, Y_TOP),
    (X_LEFT, Y_TOP),
    (X_LEFT, Y_TAB_TOP),
    (X_TAB_LEFT, Y_TAB_TOP),
    (X_TAB_LEFT, Y_TAB_BOTTOM),
    (X_LEFT, Y_TAB_BOTTOM),
])
plate = s3d.extrude("ProfileExtrusion", profile, THICKNESS, on=s3d.Frame((-(X_LEFT + X_RIGHT) / 2, -(Y_BOTTOM + Y_TOP) / 2, OFFSET_DISTANCE)))