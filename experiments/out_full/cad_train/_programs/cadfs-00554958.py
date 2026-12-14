import sand3d as s3d

X_LEFT = -50.09
X_STEP = -30.09
X_TIP = 0
X_RIGHT = 30
Y_BOTTOM = -33.14
Y_STEP = 4.96
Y_TOP = 44.89
EXTRUDE_OFFSET = 25
EXTRUDE_DEPTH = 30

s3d.at(s3d.extrude("ExtrudedSketch", s3d.poly([(X_LEFT, Y_TOP), (X_LEFT, Y_BOTTOM), (X_RIGHT, Y_BOTTOM), (X_RIGHT, Y_STEP), (X_TIP, Y_STEP), (X_STEP, Y_TOP)]), EXTRUDE_DEPTH), x=-(X_LEFT + X_RIGHT) / 2, y=-(Y_BOTTOM + Y_TOP) / 2)