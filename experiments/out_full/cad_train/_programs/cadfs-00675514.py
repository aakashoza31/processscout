import sand3d as s3d

X_LEFT = -31.51
X_RIGHT = 45.91
X_INNER_LEFT = -20.0
X_INNER_RIGHT = 34.39
Y_TOP = 24.03
Y_STEP = 11.08
Y_BOTTOM = -14.53
EXTRUSION_OFFSET = 25.4
EXTRUSION_DEPTH = 101.6

profile = s3d.poly([
    (X_LEFT, Y_TOP),
    (X_RIGHT, Y_TOP),
    (X_INNER_RIGHT, Y_STEP),
    (X_RIGHT, Y_STEP),
    (X_RIGHT, Y_BOTTOM),
    (X_LEFT, Y_BOTTOM),
    (X_LEFT, Y_STEP),
    (X_INNER_LEFT, Y_STEP),
])
part = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)
s3d.at(part, x=(X_LEFT + X_RIGHT) / 2, y=(Y_TOP + Y_BOTTOM) / 2, z=EXTRUSION_OFFSET)