import sand3d as s3d

X_LEFT = -46.3
X_RIGHT = 29.9
Y_BOTTOM = -63.59
Y_TOP = 12.61
X_RIGHT_SHOULDER = 4.5
X_NOTCH_TIP = -7.99
X_LEFT_SHOULDER = -20.9
Y_NOTCH_TIP = -12.98
EXTRUSION_DEPTH = 25.4

profile = s3d.poly([
    (X_LEFT - (X_LEFT + X_RIGHT) / 2, Y_BOTTOM - (Y_BOTTOM + Y_TOP) / 2),
    (X_RIGHT - (X_LEFT + X_RIGHT) / 2, Y_BOTTOM - (Y_BOTTOM + Y_TOP) / 2),
    (X_RIGHT - (X_LEFT + X_RIGHT) / 2, Y_TOP - (Y_BOTTOM + Y_TOP) / 2),
    (X_RIGHT_SHOULDER - (X_LEFT + X_RIGHT) / 2, Y_TOP - (Y_BOTTOM + Y_TOP) / 2),
    (X_NOTCH_TIP - (X_LEFT + X_RIGHT) / 2, Y_NOTCH_TIP - (Y_BOTTOM + Y_TOP) / 2),
    (X_LEFT_SHOULDER - (X_LEFT + X_RIGHT) / 2, Y_TOP - (Y_BOTTOM + Y_TOP) / 2),
    (X_LEFT - (X_LEFT + X_RIGHT) / 2, Y_TOP - (Y_BOTTOM + Y_TOP) / 2),
])
s3d.extrude("ParametricPrism", profile, EXTRUSION_DEPTH)