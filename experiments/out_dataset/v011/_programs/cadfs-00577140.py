import sand3d as s3d

X_LEFT = -266.83
X_RIGHT = 471.96
X_UPPER_RIGHT = 33.17
Y_TOP = 401.71
Y_BOTTOM = -358.29
START_OFFSET = 25
EXTRUSION_DEPTH = 20

profile = s3d.poly([
    (X_LEFT, Y_TOP),
    (X_LEFT, Y_BOTTOM),
    (X_RIGHT, Y_BOTTOM),
    (X_UPPER_RIGHT, Y_TOP),
])
part = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)
s3d.at(part, x=-(X_LEFT + X_RIGHT) / 2, y=-(Y_TOP + Y_BOTTOM) / 2, z=START_OFFSET)