import sand3d as s3d

X_RIGHT = 49.2
X_LEFT = -55.75
X_INNER = 16.25
Y_TOP = 57.44
Y_BOTTOM = -55.63
Y_DIAGONAL = -5.98
Y_INNER_TOP = 55.18
DEPTH = 50.8

profile = s3d.poly([
    (X_RIGHT, Y_TOP),
    (X_RIGHT, Y_BOTTOM),
    (X_LEFT, Y_BOTTOM),
    (X_INNER, Y_DIAGONAL),
    (X_INNER, Y_INNER_TOP),
    (X_INNER, Y_TOP),
])
part = s3d.extrude("ExtrudedProfile", profile, DEPTH)
s3d.at(part, x=-(X_RIGHT + X_LEFT) / 2, y=-(Y_TOP + Y_BOTTOM) / 2)