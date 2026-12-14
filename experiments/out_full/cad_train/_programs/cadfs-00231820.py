import sand3d as s3d

WIDTH = 78.09
HEIGHT = 37.62
STEP_INSET = 10.0
X_STEP_2 = 68.09
X_STEP_3 = 51.82
X_STEP_4 = 41.82
X_STEP_5 = 27.88
X_STEP_6 = 10.0
Y_STEP_1 = 10.76
Y_STEP_2 = 21.36
Y_STEP_3 = 26.52
Y_STEP_4 = 14.89
DEPTH = 50.0

profile = s3d.poly([
    (-WIDTH / 2, -HEIGHT / 2),
    (WIDTH / 2, -HEIGHT / 2),
    (WIDTH / 2, HEIGHT / 2),
    (X_STEP_2 - WIDTH / 2, HEIGHT / 2),
    (X_STEP_2 - WIDTH / 2, Y_STEP_4 - HEIGHT / 2),
    (X_STEP_3 - WIDTH / 2, Y_STEP_4 - HEIGHT / 2),
    (X_STEP_3 - WIDTH / 2, Y_STEP_3 - HEIGHT / 2),
    (X_STEP_4 - WIDTH / 2, Y_STEP_3 - HEIGHT / 2),
    (X_STEP_4 - WIDTH / 2, Y_STEP_1 - HEIGHT / 2),
    (X_STEP_5 - WIDTH / 2, Y_STEP_1 - HEIGHT / 2),
    (X_STEP_5 - WIDTH / 2, Y_STEP_2 - HEIGHT / 2),
    (X_STEP_6 - WIDTH / 2, Y_STEP_2 - HEIGHT / 2),
    (X_STEP_6 - WIDTH / 2, Y_STEP_1 - HEIGHT / 2),
    (-WIDTH / 2, Y_STEP_1 - HEIGHT / 2),
])
s3d.extrude("ExtrudedProfile", profile, DEPTH)