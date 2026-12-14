import sand3d as s3d

X_LEFT = -80.48
X_RIGHT = 120.03
X_CUT_LEFT = 2.73
X_CUT_RIGHT = 54.38
Y_BOTTOM = -83.39
Y_TOP = 82.39
Y_CUT_LEFT = 17.23
Y_CUT_RIGHT = -31.69
EXTRUSION_DEPTH = 42.672

profile = s3d.poly([
    (X_LEFT - (X_LEFT + X_RIGHT) / 2, Y_BOTTOM - (Y_BOTTOM + Y_TOP) / 2),
    (X_RIGHT - (X_LEFT + X_RIGHT) / 2, Y_BOTTOM - (Y_BOTTOM + Y_TOP) / 2),
    (X_RIGHT - (X_LEFT + X_RIGHT) / 2, Y_CUT_RIGHT - (Y_BOTTOM + Y_TOP) / 2),
    (X_CUT_RIGHT - (X_LEFT + X_RIGHT) / 2, Y_CUT_RIGHT - (Y_BOTTOM + Y_TOP) / 2),
    (X_CUT_RIGHT - (X_LEFT + X_RIGHT) / 2, Y_TOP - (Y_BOTTOM + Y_TOP) / 2),
    (X_CUT_LEFT - (X_LEFT + X_RIGHT) / 2, Y_TOP - (Y_BOTTOM + Y_TOP) / 2),
    (X_CUT_LEFT - (X_LEFT + X_RIGHT) / 2, Y_CUT_LEFT - (Y_BOTTOM + Y_TOP) / 2),
    (X_LEFT - (X_LEFT + X_RIGHT) / 2, Y_CUT_LEFT - (Y_BOTTOM + Y_TOP) / 2),
])
solid = s3d.extrude("ParametricSteppedSolid", profile, EXTRUSION_DEPTH)