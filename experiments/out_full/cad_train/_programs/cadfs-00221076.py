import sand3d as s3d

X_LEFT = -52.51
X_INNER = 31.43
X_RIGHT = 55.19
Y_BOTTOM = -75.22
Y_NOTCH = -56.25
Y_TOP = 74.45
THICKNESS = 76.2

body = s3d.extrude("Bracket", s3d.poly([
    (X_INNER - (X_LEFT + X_RIGHT) / 2, Y_TOP - (Y_BOTTOM + Y_TOP) / 2),
    (X_RIGHT - (X_LEFT + X_RIGHT) / 2, Y_TOP - (Y_BOTTOM + Y_TOP) / 2),
    (X_RIGHT - (X_LEFT + X_RIGHT) / 2, Y_BOTTOM - (Y_BOTTOM + Y_TOP) / 2),
    (X_LEFT - (X_LEFT + X_RIGHT) / 2, Y_BOTTOM - (Y_BOTTOM + Y_TOP) / 2),
    (X_LEFT - (X_LEFT + X_RIGHT) / 2, Y_NOTCH - (Y_BOTTOM + Y_TOP) / 2),
    (X_INNER - (X_LEFT + X_RIGHT) / 2, Y_NOTCH - (Y_BOTTOM + Y_TOP) / 2),
]), THICKNESS)