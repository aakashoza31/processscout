import sand3d as s3d

X_LEFT = -75.31
X_RIGHT = 26.29
X_LEFT_SHOULDER = -56.26
X_RIGHT_SHOULDER = 7.24
X_NOTCH = -22.39
Y_TOP = 36.05
Y_BOTTOM = -27.45
Y_NOTCH = 0.0
EXTRUSION_DEPTH = 25.4

PROFILE = [
    (X_LEFT - (X_LEFT + X_RIGHT) / 2, Y_TOP - (Y_TOP + Y_BOTTOM) / 2),
    (X_LEFT - (X_LEFT + X_RIGHT) / 2, Y_BOTTOM - (Y_TOP + Y_BOTTOM) / 2),
    (X_RIGHT - (X_LEFT + X_RIGHT) / 2, Y_BOTTOM - (Y_TOP + Y_BOTTOM) / 2),
    (X_RIGHT - (X_LEFT + X_RIGHT) / 2, Y_TOP - (Y_TOP + Y_BOTTOM) / 2),
    (X_RIGHT_SHOULDER - (X_LEFT + X_RIGHT) / 2, Y_TOP - (Y_TOP + Y_BOTTOM) / 2),
    (X_NOTCH - (X_LEFT + X_RIGHT) / 2, Y_NOTCH - (Y_TOP + Y_BOTTOM) / 2),
    (X_LEFT_SHOULDER - (X_LEFT + X_RIGHT) / 2, Y_TOP - (Y_TOP + Y_BOTTOM) / 2),
]
profile = s3d.poly(PROFILE)
part = s3d.extrude("V_Profile", profile, EXTRUSION_DEPTH)