import sand3d as s3d

SIDE = 50.8
HALF_SIDE = SIDE / 2
NOTCH_DEPTH = 25.4

body = s3d.box("Body", SIDE, SIDE, SIDE)
notch = s3d.at(s3d.box("Cutter", HALF_SIDE, HALF_SIDE, NOTCH_DEPTH), x=-SIDE / 4, y=-SIDE / 4)
s3d.cut(body, notch)