import sand3d as s3d

X_LEFT = -55.96
X_INNER_LEFT = -27.08
X_INNER_RIGHT = 27.75
X_RIGHT = 52.47
Y_BOTTOM_LEFT = -54.94
Y_TOP = 40.66
Y_PEAK_INNER = -15.9
Y_BOTTOM_RIGHT = -56.11
Y_NOTCH_RIGHT = -11.05
Y_INNER_BOTTOM = -41.53
Y_INNER_LEFT = -12.21
DEPTH = 254

profile = [
    (X_LEFT, Y_BOTTOM_LEFT),
    (X_LEFT, Y_TOP),
    (0, Y_PEAK_INNER),
    (X_RIGHT, Y_TOP),
    (X_RIGHT, Y_BOTTOM_RIGHT),
    (X_INNER_RIGHT, Y_BOTTOM_RIGHT),
    (X_INNER_RIGHT, Y_NOTCH_RIGHT),
    (27.87, -11.49),
    (0, Y_INNER_BOTTOM),
    (X_INNER_LEFT, Y_INNER_LEFT),
    (X_INNER_LEFT, -54.59),
]

shape = s3d.extrude("ExtrudedProfile", s3d.poly(profile), DEPTH)
s3d.at(shape, x=-(X_LEFT + X_RIGHT) / 2, y=-(Y_TOP + Y_BOTTOM_RIGHT) / 2)