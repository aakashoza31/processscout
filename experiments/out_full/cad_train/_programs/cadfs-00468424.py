import sand3d as s3d

HALF_SIDE = 17.78
BODY_DEPTH = 10.16
TAB_HALF_WIDTH = 9.906
TAB_HALF_HEIGHT = 2.286
TAB_DEPTH = 2.54
SLOT_HALF_WIDTH = 10.16
SLOT_HALF_HEIGHT = 2.54
SLOT_DEPTH = 2.54
TEXT_HEIGHT = 22.86
TEXT_X = -6.04
TEXT_Y = -10.16

body = s3d.box("Body", 2 * HALF_SIDE, 2 * HALF_SIDE, BODY_DEPTH)
tab_front = s3d.box("Tab front", 2 * TAB_HALF_WIDTH, TAB_DEPTH, 2 * TAB_HALF_HEIGHT)
tab_front = s3d.at(tab_front, y=HALF_SIDE + TAB_DEPTH / 2, z=BODY_DEPTH / 2 - TAB_HALF_HEIGHT)
tab_left = s3d.box("Tab left", TAB_DEPTH, 2 * TAB_HALF_WIDTH, 2 * TAB_HALF_HEIGHT)
tab_left = s3d.at(tab_left, x=-HALF_SIDE - TAB_DEPTH / 2, z=BODY_DEPTH / 2 - TAB_HALF_HEIGHT)
s3d.join(body, tab_front, tab_left)
slot_back = s3d.box("Slot back", 2 * SLOT_HALF_WIDTH, SLOT_DEPTH, 2 * SLOT_HALF_HEIGHT)
slot_back = s3d.at(slot_back, y=-HALF_SIDE + SLOT_DEPTH / 2, z=BODY_DEPTH / 2 - SLOT_HALF_HEIGHT)
slot_right = s3d.box("Slot right", SLOT_DEPTH, 2 * SLOT_HALF_WIDTH, 2 * SLOT_HALF_HEIGHT)
slot_right = s3d.at(slot_right, x=HALF_SIDE - SLOT_DEPTH / 2, z=BODY_DEPTH / 2 - SLOT_HALF_HEIGHT)
s3d.cut(body, slot_back, slot_right)
