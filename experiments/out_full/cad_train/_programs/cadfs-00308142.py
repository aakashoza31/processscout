import sand3d as s3d

X_LEFT = -42.22
X_INNER_LEFT = -25.65
X_INNER_RIGHT = 29.92
X_RIGHT = 45.64
Y_BOTTOM = -33.8
Y_LOWER_STEP = -10.58
Y_UPPER_STEP = 50.78
Y_TOP = 72.3
DEPTH = 76.2

profile = s3d.poly([
    (X_LEFT, Y_BOTTOM),
    (X_RIGHT, Y_BOTTOM),
    (X_RIGHT, Y_LOWER_STEP),
    (X_INNER_RIGHT, Y_LOWER_STEP),
    (X_INNER_RIGHT, Y_UPPER_STEP),
    (X_RIGHT, Y_UPPER_STEP),
    (X_RIGHT, Y_TOP),
    (X_LEFT, Y_TOP),
    (X_LEFT, Y_UPPER_STEP),
    (X_INNER_LEFT, Y_UPPER_STEP),
    (X_INNER_LEFT, Y_LOWER_STEP),
    (X_LEFT, Y_LOWER_STEP),
])
part = s3d.extrude("ParametricPart", profile, DEPTH)
s3d.transform(part, x=-(X_LEFT + X_RIGHT) / 2, y=-(Y_BOTTOM + Y_TOP) / 2)