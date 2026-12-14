import sand3d as s3d

X_LEFT = -64.26
X_INNER_RIGHT = 1326.24
X_RIGHT = 1389.89
Y_LEFT_STEP = -400.81
Y_RIGHT_STEP = -406.4
Y_TOP = -666.75
EXTRUSION_DEPTH = 2.3368

profile = s3d.poly([
    (X_LEFT, Y_LEFT_STEP),
    (0, Y_LEFT_STEP),
    (0, 0),
    (X_INNER_RIGHT, 0),
    (X_INNER_RIGHT, Y_RIGHT_STEP),
    (X_RIGHT, Y_RIGHT_STEP),
    (X_RIGHT, Y_TOP),
    (X_LEFT, Y_TOP),
])
part = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)
s3d.at(part, x=-(X_LEFT + X_RIGHT) / 2, y=-Y_TOP / 2)