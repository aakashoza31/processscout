import sand3d as s3d

X0 = -27.33
Y0 = -8.62
STEP = 10.0
X1 = X0 + 4 * STEP
X2 = X0 + 5 * STEP
X3 = X0 + 6 * STEP
Y1 = Y0 + STEP
Y2 = 20.91
Y3 = 16.62
Y4 = 10.34
WIDTH = X3 - X0
HEIGHT = Y2 - Y0
DEPTH = 20.0

profile = s3d.poly([
    (X0, Y0),
    (X1, Y0),
    (X1, Y1),
    (X2, Y1),
    (X2, Y0),
    (X3, Y0),
    (X3, Y2),
    (X2, Y2),
    (X2, Y3),
    (X0 + 3 * STEP, Y3),
    (X0 + 3 * STEP, Y4),
    (X0, Y1),
])
part = s3d.extrude("ExtrudedProfile", profile, DEPTH)
s3d.at(part, x=-X0-WIDTH/2, y=-Y0-HEIGHT/2)