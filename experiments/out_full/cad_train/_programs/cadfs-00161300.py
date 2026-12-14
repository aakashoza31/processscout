import sand3d as s3d

X_LEFT = -7.95
X_LOWER_STEP = -2.43
X_INNER = 0.852
X_RIGHT = 4.35
X_UPPER_STEP = -1.83
Y_UPPER = 5.58
Y_LOWER = -14.92
Y_BOTTOM = -17.67
Y_RIGHT_UPPER = 4.33
THICKNESS = 0.1524

outline = [
    (X_LEFT - (X_LEFT + X_RIGHT) / 2, Y_UPPER - (Y_UPPER + Y_BOTTOM) / 2),
    (X_LEFT - (X_LEFT + X_RIGHT) / 2, Y_LOWER - (Y_UPPER + Y_BOTTOM) / 2),
    (X_LOWER_STEP - (X_LEFT + X_RIGHT) / 2, Y_LOWER - (Y_UPPER + Y_BOTTOM) / 2),
    (X_INNER - (X_LEFT + X_RIGHT) / 2, Y_BOTTOM - (Y_UPPER + Y_BOTTOM) / 2),
    (X_RIGHT - (X_LEFT + X_RIGHT) / 2, Y_BOTTOM - (Y_UPPER + Y_BOTTOM) / 2),
    (X_RIGHT - (X_LEFT + X_RIGHT) / 2, Y_RIGHT_UPPER - (Y_UPPER + Y_BOTTOM) / 2),
    (X_INNER - (X_LEFT + X_RIGHT) / 2, Y_RIGHT_UPPER - (Y_UPPER + Y_BOTTOM) / 2),
    (X_UPPER_STEP - (X_LEFT + X_RIGHT) / 2, Y_UPPER - (Y_UPPER + Y_BOTTOM) / 2),
]

s3d.extrude("ExtrudedSketch", s3d.poly(outline), THICKNESS)