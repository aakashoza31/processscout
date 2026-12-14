import sand3d as s3d

WIDTH = 45
HEIGHT = 510
SLOT_WIDTH = 10
SLOT_BOTTOM = 440
SLOT_TOP = 500
CUT_DEPTH = 30

body = s3d.box("Part", WIDTH, WIDTH, HEIGHT)
slot_height = SLOT_TOP - SLOT_BOTTOM
cutter_x = s3d.box("side slot tool", CUT_DEPTH, SLOT_WIDTH, slot_height)
cutter_x = s3d.at(cutter_x, x=WIDTH / 2 - CUT_DEPTH / 2, z=SLOT_BOTTOM)
body = s3d.cut(body, cutter_x)
cutter_y = s3d.box("adjacent slot tool", SLOT_WIDTH, CUT_DEPTH, slot_height)
cutter_y = s3d.at(cutter_y, y=-(WIDTH / 2 - CUT_DEPTH / 2), z=SLOT_BOTTOM)
body = s3d.cut(body, cutter_y)