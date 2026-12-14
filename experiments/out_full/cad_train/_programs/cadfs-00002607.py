import sand3d as s3d

PLATE_WIDTH = 100.0
PLATE_DEPTH = 61.0
PLATE_THICKNESS = 3.0
OUTER_CORNER_RADIUS = 2.0
NOTCH_RADIUS = 10.5
NOTCH_CENTER_Y = 13.5
RAIL_WIDTH = 3.0
RAIL_INNER_X = 44.4
RAIL_OUTER_X = 47.4
RAIL_Y_MIN = -27.6
RAIL_Y_MAX = 30.5
RAIL_HEIGHT = 3.0
SLOT_CENTER_X = -38.0
SLOT_CENTER_Y = -13.0
SLOT_WIDTH = 6.0
SLOT_HEIGHT = 25.0
SLOT_CORNER_RADIUS = 2.0

part = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH, r=OUTER_CORNER_RADIUS), PLATE_THICKNESS)
rail_length = RAIL_Y_MAX - RAIL_Y_MIN
rail_center_y = (RAIL_Y_MIN + RAIL_Y_MAX) / 2
rail_center_x = (RAIL_INNER_X + RAIL_OUTER_X) / 2
left_rail = s3d.at(s3d.box("Left rail", RAIL_WIDTH, rail_length, RAIL_HEIGHT), x=-rail_center_x, y=rail_center_y, z=PLATE_THICKNESS)
right_rail = s3d.at(s3d.box("Right rail", RAIL_WIDTH, rail_length, RAIL_HEIGHT), x=rail_center_x, y=rail_center_y, z=PLATE_THICKNESS)
s3d.join(part, left_rail, right_rail)
s3d.hole(part, 2 * NOTCH_RADIUS, on=(0, NOTCH_CENTER_Y))
notch_throat = s3d.at(s3d.box("Notch throat", 2 * NOTCH_RADIUS, PLATE_DEPTH / 2 - NOTCH_CENTER_Y, PLATE_THICKNESS + RAIL_HEIGHT + 1), y=(PLATE_DEPTH / 2 + NOTCH_CENTER_Y) / 2, z=-1)
s3d.cut(part, notch_throat)
slot = s3d.extrude("Slot cutter", s3d.rect(SLOT_WIDTH, SLOT_HEIGHT, r=SLOT_CORNER_RADIUS), PLATE_THICKNESS + RAIL_HEIGHT + 1)
s3d.cut(part, s3d.at(slot, x=SLOT_CENTER_X, y=SLOT_CENTER_Y, z=-1))