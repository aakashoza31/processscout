import sand3d as s3d

X_NEG_101 = -101.0
X_NEG_98 = -98.0
X_NEG_88 = -88.0
X_NEG_68 = -68.0
X_NEG_48 = -48.0
X_NEG_28 = -28.0
X_NEG_10 = -10.0
X_ZERO = 0.0
X_10 = 10.0
X_28 = 28.0
X_48 = 48.0
X_68 = 68.0
X_88 = 88.0
X_98 = 98.0
X_101 = 101.0
Y_BOTTOM = -10.79
Y_LOWER = -7.79
Y_CENTER_LOWER = -3.79
Y_UPPER = 4.21
Y_TOP = 7.21
EXTRUDE_DEPTH = 3.0

# Stepped-profile sketch vertices; named dimensions expose the repeated stations.
STEPPED_PROFILE = s3d.poly([
    (X_NEG_28, Y_BOTTOM), (X_ZERO, Y_BOTTOM), (X_28, Y_BOTTOM),
    (X_28, Y_LOWER), (X_48, Y_LOWER), (X_48, Y_BOTTOM),
    (X_68, Y_BOTTOM), (X_68, Y_LOWER), (X_88, Y_LOWER),
    (X_88, Y_BOTTOM), (X_98, Y_BOTTOM), (X_98, Y_LOWER),
    (X_101, Y_LOWER), (X_101, Y_UPPER), (X_88, Y_UPPER),
    (X_88, Y_TOP), (X_68, Y_TOP), (X_68, Y_UPPER),
    (X_48, Y_UPPER), (X_48, Y_TOP), (X_28, Y_TOP),
    (X_28, Y_UPPER), (X_10, Y_UPPER), (X_10, Y_CENTER_LOWER),
    (X_ZERO, Y_CENTER_LOWER), (-X_10, Y_CENTER_LOWER),
    (-X_10, Y_UPPER), (X_NEG_28, Y_UPPER), (X_NEG_28, Y_TOP),
    (X_NEG_48, Y_TOP), (X_NEG_48, Y_UPPER), (X_NEG_68, Y_UPPER),
    (X_NEG_68, Y_TOP), (X_NEG_88, Y_TOP), (X_NEG_88, Y_UPPER),
    (X_NEG_101, Y_UPPER), (X_NEG_101, Y_LOWER), (X_NEG_98, Y_LOWER),
    (X_NEG_98, Y_BOTTOM), (X_NEG_88, Y_BOTTOM), (X_NEG_88, Y_LOWER),
    (X_NEG_68, Y_LOWER), (X_NEG_68, Y_BOTTOM), (X_NEG_48, Y_BOTTOM),
    (X_NEG_48, Y_LOWER), (X_NEG_28, Y_LOWER),
])
part = s3d.extrude("ParametricExtrusion", STEPPED_PROFILE, EXTRUDE_DEPTH, both=True)
s3d.at(part, y=1.79, z=EXTRUDE_DEPTH / 2)
