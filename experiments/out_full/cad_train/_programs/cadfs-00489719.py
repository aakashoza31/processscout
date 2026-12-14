import sand3d as s3d

X_LEFT = -43.78
X_RIGHT = 38.77
Y_BOTTOM = -52.22
Y_SHOULDER = 9.5
Y_TOP = 11.28
X_TOP_LEFT = -33.87
X_TOP_RIGHT = 28.6
THICKNESS = 5.08

outline = [
    (X_LEFT, Y_BOTTOM),
    (X_RIGHT, Y_BOTTOM),
    (X_RIGHT, Y_SHOULDER),
    (X_TOP_RIGHT, Y_SHOULDER),
    (X_TOP_RIGHT, Y_TOP),
    (X_TOP_LEFT, Y_TOP),
    (X_TOP_LEFT, Y_SHOULDER),
    (X_LEFT, Y_SHOULDER),
]
plate = s3d.extrude("ExtrudedSketch", s3d.poly(outline), THICKNESS)
s3d.at(plate, x=-(X_LEFT + X_RIGHT) / 2, y=-(Y_BOTTOM + Y_TOP) / 2)