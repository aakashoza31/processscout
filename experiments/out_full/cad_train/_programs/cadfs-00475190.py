import sand3d as s3d

WIDTH = 81.18
DEPTH = 54.12
HEIGHT = 25.4
OPENING_WIDTH = 62.64
OPENING_DEPTH = 35.58
OPENING_X = -2.921
OPENING_Y = 2.921

outer = s3d.extrude("frame", s3d.rect(WIDTH, DEPTH), HEIGHT)
cutter = s3d.at(s3d.extrude("opening cutter", s3d.rect(OPENING_WIDTH, OPENING_DEPTH), HEIGHT * 3), x=OPENING_X, y=OPENING_Y, z=-HEIGHT)
s3d.cut(outer, cutter)