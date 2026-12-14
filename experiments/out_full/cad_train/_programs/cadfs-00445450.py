import sand3d as s3d

OUTER_RADIUS = 100.0
INNER_RADIUS = 50.0
HEIGHT = 180.0
SLOT_X_START = -10.0
SLOT_X_END = 10.45
SLOT_Y_START = -40.38
SLOT_Y_END = -60.0

body = s3d.cylinder("Body", 2 * OUTER_RADIUS, HEIGHT)
s3d.hole(body, 2 * INNER_RADIUS)
slot = s3d.at(s3d.box("Slot", SLOT_X_END - SLOT_X_START, SLOT_Y_END - SLOT_Y_START, HEIGHT), x=(SLOT_X_START + SLOT_X_END) / 2, y=(SLOT_Y_START + SLOT_Y_END) / 2)
s3d.cut(body, slot)