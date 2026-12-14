import sand3d as s3d
LENGTH = 185
HEIGHT = 135
DEPTH = 60
WALL = 5
FRONT_WALL = 25
CUT_DEPTH = 25
SLOT_HEIGHT = 10
SLOT_RADIUS = 5
SLOT_CENTER_Z = 20
SLOT_START_Y = 15
SLOT_END_Y = 60
body = s3d.box("ParametricSolid", LENGTH, DEPTH, HEIGHT)
recess = s3d.at(s3d.box("Rear recess", LENGTH - 2 * WALL, DEPTH - FRONT_WALL, HEIGHT - 2 * WALL), y=-(DEPTH - FRONT_WALL) / 2 + WALL, z=WALL)
s3d.cut(body, recess)
slot = s3d.at(s3d.box("Side slot", CUT_DEPTH, SLOT_END_Y - SLOT_START_Y, SLOT_HEIGHT), x=-LENGTH / 2 + CUT_DEPTH / 2, y=(SLOT_START_Y + SLOT_END_Y) / 2 - DEPTH / 2 + 25, z=SLOT_CENTER_Z - SLOT_HEIGHT / 2)
round_end = s3d.at(s3d.cylinder("Rounded slot end", SLOT_RADIUS * 2, CUT_DEPTH), x=-LENGTH / 2, y=SLOT_START_Y - DEPTH / 2 + 25, z=SLOT_CENTER_Z - SLOT_RADIUS, ry=90)
slot = s3d.join(slot, round_end)
s3d.cut(body, slot)