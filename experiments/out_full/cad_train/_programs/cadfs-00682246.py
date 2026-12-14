import sand3d as s3d

X_LEFT = -71.89
X_RIGHT = -16.52
X_INNER_LEFT = -54.71
X_INNER_RIGHT = -32.94
Y_BASE = 3.53
Y_LEFT_TOP = 19.57
Y_RIGHT_TOP = 19.19
Y_UPPER = 49.36
EXTRUSION_DEPTH = 50.8
EXTRUSION_OFFSET = 25.4

profile = s3d.poly([
    (X_LEFT - (X_LEFT + X_RIGHT) / 2, Y_LEFT_TOP - (Y_BASE + Y_UPPER) / 2),
    (X_LEFT - (X_LEFT + X_RIGHT) / 2, Y_BASE - (Y_BASE + Y_UPPER) / 2),
    (X_RIGHT - (X_LEFT + X_RIGHT) / 2, Y_BASE - (Y_BASE + Y_UPPER) / 2),
    (X_RIGHT - (X_LEFT + X_RIGHT) / 2, Y_RIGHT_TOP - (Y_BASE + Y_UPPER) / 2),
    (X_INNER_RIGHT - (X_LEFT + X_RIGHT) / 2, Y_LEFT_TOP - (Y_BASE + Y_UPPER) / 2),
    (X_INNER_RIGHT - (X_LEFT + X_RIGHT) / 2, Y_UPPER - (Y_BASE + Y_UPPER) / 2),
    (X_INNER_LEFT - (X_LEFT + X_RIGHT) / 2, Y_UPPER - (Y_BASE + Y_UPPER) / 2),
    (X_INNER_LEFT - (X_LEFT + X_RIGHT) / 2, Y_LEFT_TOP - (Y_BASE + Y_UPPER) / 2),
])
s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)