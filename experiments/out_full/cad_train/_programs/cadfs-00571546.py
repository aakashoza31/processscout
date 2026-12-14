import sand3d as s3d

X_LEFT = -34.51
X_INNER = -8.22
X_RIGHT = 28.19
Y_TOP = 51.95
Y_UPPER = 25.91
Y_INNER_BOTTOM = -11.76
Y_BOTTOM = -37.79
EXTRUSION_DEPTH = 50.8

profile = s3d.poly([
    (X_LEFT - (X_LEFT + X_RIGHT) / 2, Y_TOP - (Y_TOP + Y_BOTTOM) / 2),
    (X_LEFT - (X_LEFT + X_RIGHT) / 2, Y_UPPER - (Y_TOP + Y_BOTTOM) / 2),
    (X_INNER - (X_LEFT + X_RIGHT) / 2, Y_UPPER - (Y_TOP + Y_BOTTOM) / 2),
    (X_INNER - (X_LEFT + X_RIGHT) / 2, Y_INNER_BOTTOM - (Y_TOP + Y_BOTTOM) / 2),
    (X_LEFT - (X_LEFT + X_RIGHT) / 2, Y_INNER_BOTTOM - (Y_TOP + Y_BOTTOM) / 2),
    (X_LEFT - (X_LEFT + X_RIGHT) / 2, Y_BOTTOM - (Y_TOP + Y_BOTTOM) / 2),
    (X_RIGHT - (X_LEFT + X_RIGHT) / 2, Y_BOTTOM - (Y_TOP + Y_BOTTOM) / 2),
    (X_RIGHT - (X_LEFT + X_RIGHT) / 2, Y_TOP - (Y_TOP + Y_BOTTOM) / 2),
])
part = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)