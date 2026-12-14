import sand3d as s3d

HALF_WIDTH = 44.45
WIDTH = 2 * HALF_WIDTH
LENGTH = 1219.2
SLOT_HALF_WIDTH = 9.525
SLOT_WIDTH = 2 * SLOT_HALF_WIDTH
SLOT_HEIGHT = 63.5
SLOT_CENTER_1 = 679.45
SLOT_CENTER_2 = 1149.35

body = s3d.box("square_bar", WIDTH, WIDTH, LENGTH)
slot_profile = s3d.rect(WIDTH + WIDTH, SLOT_WIDTH)
slot_1 = s3d.at(s3d.extrude("slot_1", slot_profile, SLOT_HEIGHT), z=SLOT_CENTER_1 - SLOT_HEIGHT / 2)
slot_2 = s3d.at(s3d.extrude("slot_2", slot_profile, SLOT_HEIGHT), z=SLOT_CENTER_2 - SLOT_HEIGHT / 2)
s3d.cut(body, slot_1, slot_2)