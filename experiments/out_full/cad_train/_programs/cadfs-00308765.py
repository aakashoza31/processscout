import sand3d as s3d

X_LEFT = -68.87
X_RIGHT = 20.03
X_SLOPE = -30.77
X_STEP = -10.45
Y_BOTTOM = -57.35
Y_TOP = 6.15
Y_STEP = -19.25
MAIN_DEPTH = 63.5
STEP_DEPTH = 38.1

main = s3d.extrude("MainBody", s3d.poly([(X_LEFT, Y_BOTTOM), (X_RIGHT, Y_BOTTOM), (X_SLOPE, Y_TOP), (X_LEFT, Y_TOP)]), MAIN_DEPTH)
step = s3d.extrude("FrontStep", s3d.poly([(X_STEP, Y_BOTTOM), (X_RIGHT, Y_BOTTOM), (X_RIGHT, Y_STEP), (X_STEP, Y_STEP)]), STEP_DEPTH)
s3d.join(main, step)