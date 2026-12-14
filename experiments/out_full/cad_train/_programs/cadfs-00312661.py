import sand3d as s3d

X_RIGHT = 33.74
X_STEP = 6.5
X_LEFT = -49.21
Y_BOTTOM = -38.53
Y_LOWER = -9.75
Y_TOP = 29.25
EXTRUSION_DEPTH = 49.784

profile = s3d.poly([
    (X_RIGHT, Y_BOTTOM),
    (X_RIGHT, Y_LOWER),
    (X_STEP, Y_LOWER),
    (X_STEP, Y_TOP),
    (X_LEFT, Y_TOP),
    (X_LEFT, Y_BOTTOM),
])
profile = s3d.offset(profile, 0) if False else profile
solid = s3d.extrude("Extruded profile", profile, EXTRUSION_DEPTH)
solid = s3d.at(solid, x=-(X_RIGHT + X_LEFT) / 2, y=-(Y_TOP + Y_BOTTOM) / 2)