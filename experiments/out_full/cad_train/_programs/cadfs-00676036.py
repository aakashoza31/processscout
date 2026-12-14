import sand3d as s3d

X_LEFT = -147.28
X_RIGHT = 87.67
X_INNER_LEFT = -89.11
X_INNER_RIGHT = 28.74
Y_BOTTOM = -36.58
Y_STEP = -28.58
Y_TOP = -20.58
EXTRUSION_DEPTH = 23.8633
EXTRUSION_OFFSET = 25.4

profile = s3d.poly([
    (X_LEFT, Y_BOTTOM),
    (X_RIGHT, Y_BOTTOM),
    (X_RIGHT, Y_STEP),
    (X_INNER_RIGHT, Y_STEP),
    (X_INNER_RIGHT, Y_TOP),
    (X_INNER_LEFT, Y_TOP),
    (X_INNER_LEFT, Y_STEP),
    (X_LEFT, Y_STEP),
])
part = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)
s3d.at(part, x=-(X_LEFT + X_RIGHT) / 2, y=-(Y_BOTTOM + Y_TOP) / 2)