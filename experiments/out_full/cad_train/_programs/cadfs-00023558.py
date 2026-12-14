import sand3d as s3d

X_START = 0
X_RIGHT = 51.46
X_UPPER_RIGHT = 42.24
X_UPPER_LEFT = -12.93
Y_LOWER = 0
Y_UPPER = 52.05
DEPTH = 25.4

profile = s3d.poly([(X_START, Y_LOWER), (X_RIGHT, Y_LOWER), (X_UPPER_RIGHT, Y_UPPER), (X_UPPER_LEFT, Y_UPPER)])
part = s3d.extrude("ExtrudedProfile", profile, DEPTH)
s3d.at(part, x=-(X_RIGHT + X_UPPER_LEFT) / 2, y=-(Y_LOWER + Y_UPPER) / 2)