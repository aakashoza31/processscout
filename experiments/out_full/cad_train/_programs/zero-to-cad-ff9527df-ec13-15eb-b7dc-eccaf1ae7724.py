import sand3d as s3d

BASE_WIDTH = 100
BASE_DEPTH = 40
BASE_HEIGHT = 30
OPENING_WIDTH = 20
OPENING_HEIGHT = 18
CUT_DEPTH = 30
CUTTER_EXTRA = 0.1

base = s3d.box("Base", BASE_WIDTH, BASE_DEPTH, BASE_HEIGHT)
cutter_length = CUT_DEPTH + CUTTER_EXTRA
cutter_center_x = BASE_WIDTH / 2 - CUT_DEPTH / 2 + CUTTER_EXTRA / 2
cutter = s3d.at(s3d.box("Opening cutter", cutter_length, OPENING_WIDTH, OPENING_HEIGHT), x=cutter_center_x, z=(BASE_HEIGHT - OPENING_HEIGHT) / 2)
s3d.cut(base, cutter)