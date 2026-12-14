import sand3d as s3d

X_RIGHT = 49.52
X_LEFT = -33.43
X_UPPER_INNER = 13.93
Y_LOWER = -36.06
Y_RIGHT = -17.49
Y_UPPER = 37.3
DEPTH = 63.5

profile = s3d.poly([
    (X_RIGHT, Y_RIGHT),
    (X_RIGHT, Y_LOWER),
    (X_LEFT, Y_LOWER),
    (X_LEFT, Y_UPPER),
    (X_UPPER_INNER, Y_UPPER),
])
shape = s3d.extrude("ExtrudedProfile", profile, DEPTH)
s3d.at(shape, x=-(X_RIGHT + X_LEFT) / 2, y=-(Y_UPPER + Y_LOWER) / 2)