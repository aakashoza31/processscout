import sand3d as s3d
SIDE = 12.7
SLOT_WIDTH = 1.5875
HALF_SIDE = SIDE / 2
SLOT_HEIGHT = HALF_SIDE
CUTTER_DEPTH = SIDE + 2.0
CUTTER_HEIGHT = SLOT_HEIGHT + 2.0
body = s3d.box("Body", SIDE, SIDE, SIDE)
cutter = s3d.at(s3d.box("SlotCutter", SLOT_WIDTH, CUTTER_DEPTH, CUTTER_HEIGHT), z=-2.0)
s3d.cut(body, cutter)
