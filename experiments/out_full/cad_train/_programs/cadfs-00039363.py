import sand3d as s3d

X_LEFT = -27.7
X_RIGHT = 7.3
X_INNER = 3.98
Y_UPPER = -43.75
Y_LOWER = -53.75
Y_STEP = -23.75
Y_PEAK = -8.88
EXTRUSION_DEPTH = 10

profile = s3d.poly([
    (X_LEFT, Y_UPPER),
    (X_LEFT, Y_LOWER),
    (X_RIGHT, Y_LOWER),
    (X_INNER, Y_PEAK),
    (X_LEFT, Y_STEP),
])
part = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)
s3d.at(part, x=-(X_LEFT + X_RIGHT) / 2, y=-(Y_LOWER + Y_PEAK) / 2)