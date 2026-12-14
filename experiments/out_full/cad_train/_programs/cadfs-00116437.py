import sand3d as s3d

BASE_WIDTH = 76.2
BASE_LENGTH = 152.4
BASE_DEPTH = 25.4
POCKET_WIDTH = 25.4
POCKET_LENGTH = 151.36
POCKET_DEPTH = 12.7
POCKET_X = 1.15
POCKET_Y = 0.161

base = s3d.box("Extruded_Base", BASE_WIDTH, BASE_LENGTH, BASE_DEPTH)
cutter = s3d.extrude("Pocket_Cutter", s3d.rect(POCKET_WIDTH, POCKET_LENGTH), POCKET_DEPTH)
cutter = s3d.at(cutter, x=POCKET_X, y=POCKET_Y)
s3d.cut(base, cutter)