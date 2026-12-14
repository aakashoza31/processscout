import sand3d as s3d

X_STEP = -1034.75
X_INNER = -552.15
X_RIGHT = 1251.25
Y_BOTTOM = -1328.25
Y_STEP = -769.45
Y_TOP = 1237.15
DEPTH = 12.7

PROFILE = [
    (X_INNER - (X_RIGHT + X_STEP) / 2, Y_STEP - (Y_TOP + Y_BOTTOM) / 2),
    (X_STEP - (X_RIGHT + X_STEP) / 2, Y_STEP - (Y_TOP + Y_BOTTOM) / 2),
    (X_STEP - (X_RIGHT + X_STEP) / 2, Y_BOTTOM - (Y_TOP + Y_BOTTOM) / 2),
    (X_RIGHT - (X_RIGHT + X_STEP) / 2, Y_BOTTOM - (Y_TOP + Y_BOTTOM) / 2),
    (X_RIGHT - (X_RIGHT + X_STEP) / 2, Y_TOP - (Y_TOP + Y_BOTTOM) / 2),
    (X_INNER - (X_RIGHT + X_STEP) / 2, Y_TOP - (Y_TOP + Y_BOTTOM) / 2),
]

s3d.extrude("ExtrudedProfile", s3d.poly(PROFILE), DEPTH)