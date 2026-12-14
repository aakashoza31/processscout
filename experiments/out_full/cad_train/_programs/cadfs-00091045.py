import sand3d as s3d

LEFT_X = -275.09
RIGHT_X = 274.31
FRONT_Y = -279.34
BACK_Y = 300.04
HEIGHT = 1430.274
CUT_SIZE = 12.7
CUT_DEPTH = 25.4
CUT_Y = 266.64
CUT_Z = 1189.16
WIDTH = RIGHT_X - LEFT_X
DEPTH = BACK_Y - FRONT_Y
X_CENTRE = (LEFT_X + RIGHT_X) / 2
Y_CENTRE = (FRONT_Y + BACK_Y) / 2

body = s3d.box("Body", WIDTH, DEPTH, HEIGHT)
body = s3d.at(body, x=X_CENTRE, y=Y_CENTRE)
cutter = s3d.box("Cutout", CUT_DEPTH, CUT_SIZE, CUT_SIZE)
cutter = s3d.at(cutter, x=LEFT_X + CUT_DEPTH / 2, y=CUT_Y + CUT_SIZE / 2, z=CUT_Z + CUT_SIZE / 2)
s3d.cut(body, cutter)
