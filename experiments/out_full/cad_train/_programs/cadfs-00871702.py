import sand3d as s3d

X_LEFT = -52.97
X_RIGHT = 53.39
X_NOTCH_LEFT = -18.32
X_NOTCH_RIGHT = 17.45
Y_BOTTOM = -25.48
Y_SHOULDER = 19.9
Y_TOP = 37.07
EXTRUDE_DEPTH = 25.4
EXTRUDE_OFFSET = 25.4

profile = s3d.poly([
    (X_LEFT, Y_BOTTOM),
    (X_RIGHT, Y_BOTTOM),
    (X_RIGHT, Y_SHOULDER),
    (X_NOTCH_RIGHT, Y_SHOULDER),
    (X_NOTCH_RIGHT, Y_TOP),
    (X_NOTCH_LEFT, Y_TOP),
    (X_NOTCH_LEFT, Y_SHOULDER),
    (X_LEFT, Y_SHOULDER),
])
part = s3d.extrude("ExtrudedProfile", profile, EXTRUDE_DEPTH)
s3d.at(part, x=-(X_LEFT + X_RIGHT) / 2, y=-(Y_BOTTOM + Y_TOP) / 2, z=EXTRUDE_OFFSET)