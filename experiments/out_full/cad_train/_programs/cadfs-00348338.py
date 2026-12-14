import sand3d as s3d

X_LEFT = -27.97
X_INNER = -12.03
X_RIGHT = 8.72
Y_BOTTOM = -21.36
Y_STEP = 0.0
Y_INNER_LOW = 11.43
Y_INNER_HIGH = 24.97
Y_TOP = 41.21
DEPTH = 127.0

profile = s3d.poly([
    (-(X_LEFT + X_RIGHT) / 2, Y_STEP - (Y_BOTTOM + Y_TOP) / 2),
    (-(X_LEFT + X_RIGHT) / 2, Y_TOP - (Y_BOTTOM + Y_TOP) / 2),
    (X_LEFT - (X_LEFT + X_RIGHT) / 2, Y_TOP - (Y_BOTTOM + Y_TOP) / 2),
    (X_LEFT - (X_LEFT + X_RIGHT) / 2, Y_INNER_HIGH - (Y_BOTTOM + Y_TOP) / 2),
    (X_INNER - (X_LEFT + X_RIGHT) / 2, Y_INNER_HIGH - (Y_BOTTOM + Y_TOP) / 2),
    (X_INNER - (X_LEFT + X_RIGHT) / 2, Y_INNER_LOW - (Y_BOTTOM + Y_TOP) / 2),
    (X_INNER - (X_LEFT + X_RIGHT) / 2, Y_BOTTOM - (Y_BOTTOM + Y_TOP) / 2),
    (X_RIGHT - (X_LEFT + X_RIGHT) / 2, Y_BOTTOM - (Y_BOTTOM + Y_TOP) / 2),
    (X_RIGHT - (X_LEFT + X_RIGHT) / 2, Y_STEP - (Y_BOTTOM + Y_TOP) / 2),
])
s3d.extrude("Extruded profile", profile, DEPTH)