import sand3d as s3d

X_LEFT = -47.85
X_INNER = -41.85
X_RIGHT = -15.88
Y_BOTTOM_LEFT = 28.87
Y_TOP = 60.83
Y_INNER = 35.06
Y_BOTTOM_RIGHT = 27.67
EXTRUSION_DEPTH = 25.4

profile = s3d.poly([
    (X_LEFT, Y_BOTTOM_LEFT),
    (X_LEFT, Y_TOP),
    (X_INNER, Y_TOP),
    (X_INNER, Y_INNER),
    (X_RIGHT, Y_INNER),
    (X_RIGHT, Y_BOTTOM_RIGHT),
])
part = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)
s3d.at(part, x=-(X_LEFT + X_RIGHT) / 2, y=-(Y_BOTTOM_LEFT + Y_TOP) / 2)