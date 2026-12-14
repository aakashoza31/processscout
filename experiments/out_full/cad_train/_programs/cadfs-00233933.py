import sand3d as s3d

X0 = 0
X1 = 8
X2 = 40
X3 = 120
X4 = 172
X5 = 212
X6 = 264
X7 = 344
X8 = 376
X9 = 384
Y_TOP = 58
Y_ZERO = 0
Y_STEP = -60
Y_LOWER = -68
THICKNESS = 8

profile = s3d.poly([
    (X0-X9/2, Y_ZERO+5), (X1-X9/2, Y_ZERO+5),
    (X1-X9/2, Y_STEP+5), (X2-X9/2, Y_STEP+5),
    (X2-X9/2, Y_LOWER+5), (X3-X9/2, Y_LOWER+5),
    (X3-X9/2, Y_STEP+5), (X4-X9/2, Y_STEP+5),
    (X4-X9/2, Y_LOWER+5), (X5-X9/2, Y_LOWER+5),
    (X5-X9/2, Y_STEP+5), (X6-X9/2, Y_STEP+5),
    (X6-X9/2, Y_LOWER+5), (X7-X9/2, Y_LOWER+5),
    (X7-X9/2, Y_STEP+5), (X8-X9/2, Y_STEP+5),
    (X8-X9/2, Y_ZERO+5), (X9-X9/2, Y_ZERO+5),
    (X9-X9/2, Y_TOP+5), (X0-X9/2, Y_TOP+5)
])
part = s3d.extrude("Part", profile, THICKNESS)