import sand3d as s3d

WIDTH = 54
DEPTH = 32
HEIGHT = 350
SLOT_WIDTH = 12
SLOT_DEPTH = 165

body = s3d.box("forked bar", WIDTH, DEPTH, HEIGHT)
slot = s3d.at(s3d.box("slot tool", SLOT_WIDTH, DEPTH + 2, SLOT_DEPTH), z=HEIGHT - SLOT_DEPTH)
s3d.cut(body, slot)
