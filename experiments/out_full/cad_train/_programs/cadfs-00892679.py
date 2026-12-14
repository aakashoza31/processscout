import sand3d as s3d

X_RIGHT = 41.09
X_LEFT = -21.86
X_UPPER = -8.97
Y_TOP = 8.7
Y_BOTTOM = -28.42
Y_UPPER = 38.79
EXTRUSION_DEPTH = 25.4

X_CENTER = (X_RIGHT + X_LEFT) / 2
Y_CENTER = (Y_UPPER + Y_BOTTOM) / 2
profile = [
    (X_RIGHT - X_CENTER, Y_TOP - Y_CENTER),
    (X_RIGHT - X_CENTER, Y_BOTTOM - Y_CENTER),
    (X_LEFT - X_CENTER, Y_BOTTOM - Y_CENTER),
    (X_UPPER - X_CENTER, Y_UPPER - Y_CENTER),
]
solid = s3d.extrude("ExtrudedTriangle", s3d.poly(profile), EXTRUSION_DEPTH)