import sand3d as s3d

WIDTH = 254.0
HEIGHT = 152.4
THICKNESS = 50.8
SLOT_BOTTOM = 57.15
OUTER_TAB_EDGE = 104.14
INNER_SLOT_EDGE = 91.44
WEDGE_DEPTH = 33.23

plate = s3d.extrude("Plate", s3d.rect(WIDTH, HEIGHT), THICKNESS)
slot_height = HEIGHT / 2 - SLOT_BOTTOM
slot_center_y = (HEIGHT / 2 + SLOT_BOTTOM) / 2
left_slot = s3d.at(s3d.box("left slot", WIDTH / 2 - OUTER_TAB_EDGE, slot_height, THICKNESS * 2), x=-(WIDTH / 2 + OUTER_TAB_EDGE) / 2, y=slot_center_y, z=-THICKNESS / 2)
center_slot = s3d.at(s3d.box("center slot", 2 * INNER_SLOT_EDGE, slot_height, THICKNESS * 2), y=slot_center_y, z=-THICKNESS / 2)
right_slot = s3d.at(s3d.box("right slot", WIDTH / 2 - OUTER_TAB_EDGE, slot_height, THICKNESS * 2), x=(WIDTH / 2 + OUTER_TAB_EDGE) / 2, y=slot_center_y, z=-THICKNESS / 2)
s3d.cut(plate, left_slot, center_slot, right_slot)