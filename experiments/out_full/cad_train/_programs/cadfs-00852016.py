import sand3d as s3d

X_LEFT = 0
X_STEP = 25
X_SHOULDER = 62.5
X_RIGHT = 68.5
Y_TOP = 0
Y_LOWER = -6
Y_BOTTOM = -10
Y_HIGH = 44
EXTRUSION_DEPTH = 50

profile = s3d.poly([
    (X_LEFT, Y_TOP),
    (X_LEFT, Y_LOWER),
    (X_STEP, Y_LOWER),
    (X_STEP, Y_BOTTOM),
    (X_SHOULDER, Y_BOTTOM),
    (X_SHOULDER, Y_LOWER),
    (X_RIGHT, Y_LOWER),
    (X_RIGHT, Y_HIGH),
    (X_SHOULDER - 5, Y_HIGH),
    (X_SHOULDER - 5, Y_TOP),
])
part = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH, both=True)
s3d.at(part, x=-(X_LEFT + X_RIGHT) / 2, y=-(Y_TOP + Y_HIGH) / 2, z=EXTRUSION_DEPTH / 2)