import sand3d as s3d

X_LEFT = -23.91
X_TOP_RIGHT = 26.89
X_RIGHT = 77.68
Y_TOP = 81.37
Y_SHOULDER = 29.52
Y_BOTTOM_RIGHT = -21.28
Y_BOTTOM_LEFT = -20.23
EXTRUSION_DEPTH = 50.8

profile = [
    (X_LEFT, Y_TOP),
    (X_TOP_RIGHT, Y_TOP),
    (X_RIGHT, Y_SHOULDER),
    (X_RIGHT, Y_BOTTOM_RIGHT),
    (X_LEFT, Y_BOTTOM_LEFT),
]
part = s3d.extrude("ExtrudedProfile", s3d.poly(profile), EXTRUSION_DEPTH)
part = s3d.at(part, x=-(X_LEFT + X_RIGHT) / 2, y=-(Y_TOP + Y_BOTTOM_LEFT) / 2)