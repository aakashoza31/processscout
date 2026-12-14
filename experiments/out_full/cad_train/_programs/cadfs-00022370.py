import sand3d as s3d

X_LEFT = -76.23
X_RIGHT_BOTTOM = -47.1
X_RIGHT_TOP = -47.21
Y_BOTTOM = -77.14
Y_LEFT_TOP = 74.38
Y_RIGHT_TOP = 73.39
DEPTH = 25.4
HOLE_X = -61.72
HOLE_Y_1 = -1.38
HOLE_Y_2 = -29.01
HOLE_Y_3 = -57.21
HOLE_Y_4 = 31.27
HOLE_Y_5 = 60.52
HOLE_R_1 = 10.4
HOLE_R_2 = 10.15
HOLE_R_3 = 10.31
HOLE_R_4 = 10.51
HOLE_R_5 = 10.42

part = s3d.extrude("Part", [(X_LEFT, Y_BOTTOM), (X_RIGHT_BOTTOM, Y_BOTTOM), (X_RIGHT_TOP, Y_RIGHT_TOP), (X_LEFT, Y_LEFT_TOP)], DEPTH)
s3d.hole(part, HOLE_R_1 * 2, on=(HOLE_X, HOLE_Y_1))
s3d.hole(part, HOLE_R_2 * 2, on=(HOLE_X, HOLE_Y_2))
s3d.hole(part, HOLE_R_3 * 2, on=(HOLE_X, HOLE_Y_3))
s3d.hole(part, HOLE_R_4 * 2, on=(HOLE_X, HOLE_Y_4))
s3d.hole(part, HOLE_R_5 * 2, on=(HOLE_X, HOLE_Y_5))
s3d.at(part, x=(X_LEFT + X_RIGHT_BOTTOM + X_RIGHT_TOP + X_LEFT) / 4, y=(Y_BOTTOM + Y_BOTTOM + Y_RIGHT_TOP + Y_LEFT_TOP) / 4)
