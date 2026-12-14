import sand3d as s3d

X_LEFT = -54.86
X_RIGHT = 25.14
X_UPPER_RIGHT = 10
X_INNER_LEFT = -29.72
X_LOWER_LEFT = -39.72
Y_BOTTOM = -46.9
Y_STEP = -34.19
Y_TOP = 0
OFFSET = 25.4
DEPTH = 40

profile = s3d.poly([
    (X_LEFT, Y_BOTTOM),
    (X_RIGHT, Y_BOTTOM),
    (X_UPPER_RIGHT, Y_STEP),
    (0, Y_STEP),
    (0, Y_TOP),
    (X_INNER_LEFT, Y_TOP),
    (X_INNER_LEFT, Y_STEP),
    (X_LOWER_LEFT, Y_STEP),
])
part = s3d.extrude("ExtrudedProfile", profile, DEPTH)
s3d.at(part, x=-(X_LEFT + X_RIGHT) / 2, y=-Y_BOTTOM / 2, z=0)