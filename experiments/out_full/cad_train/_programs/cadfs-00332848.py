import sand3d as s3d

BOTTOM_Y = -9.525
TOP_Y = 9.525
PROFILE_DEPTH = 127
X_INNER_LEFT = -3.95
X_OUTER_LEFT = -7.89
X_START = 25.4
X_END = 369.8875
X_OUTER_RIGHT = 399.23
X_RIGHT = 403.18

profile = s3d.poly([
    (X_START, BOTTOM_Y),
    (X_END, BOTTOM_Y),
    (X_END, 0),
    (X_OUTER_RIGHT, 0),
    (X_RIGHT, TOP_Y),
    (X_OUTER_LEFT, TOP_Y),
    (X_INNER_LEFT, 0),
    (X_START, 0),
])
part = s3d.extrude("ExtrudedProfile", profile, PROFILE_DEPTH)
s3d.at(part, x=-(X_START + X_RIGHT) / 2)