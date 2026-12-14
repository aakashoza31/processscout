import sand3d as s3d

X_LEFT = -57.98
X_RIGHT = 22.11
X_NOTCH = -7.89
X_UPPER = -37.98
Y_BOTTOM = -56.23
Y_NOTCH = -6.23
Y_TOP = 33.7
EXTRUSION_OFFSET = 25.0
EXTRUSION_DEPTH = 30.0

profile = s3d.poly([
    (X_LEFT, Y_BOTTOM),
    (X_RIGHT, Y_BOTTOM),
    (X_RIGHT, Y_NOTCH),
    (X_NOTCH, Y_NOTCH),
    (X_UPPER, Y_TOP),
    (X_LEFT, Y_TOP),
])
shape = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)
s3d.at(shape, x=-(X_LEFT + X_RIGHT) / 2, y=-(Y_BOTTOM + Y_TOP) / 2)