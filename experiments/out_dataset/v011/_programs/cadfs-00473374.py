import sand3d as s3d

OUTER_WIDTH = 193.1
OUTER_LENGTH = 457.2
THICKNESS = 12.7
OPENING_LEFT = 25.4
OPENING_RIGHT = 177.8
OPENING_BOTTOM = 44.26
OPENING_TOP = 298.26
HOLE_RADIUS = 12.7
HOLE_CENTERS_X = [50.8, 101.6, 142.3]
HOLE_CENTER_Y = 374.46

plate = s3d.box("Plate", OUTER_WIDTH, OUTER_LENGTH, THICKNESS)
opening_width = OPENING_RIGHT - OPENING_LEFT
opening_length = OPENING_TOP - OPENING_BOTTOM
opening_center_x = (OPENING_LEFT + OPENING_RIGHT) / 2 - OUTER_WIDTH / 2
opening_center_y = (OPENING_BOTTOM + OPENING_TOP) / 2 - OUTER_LENGTH / 2
opening = s3d.at(s3d.box("Opening", opening_width, opening_length, THICKNESS), x=opening_center_x, y=opening_center_y)
s3d.cut(plate, opening)
s3d.hole(plate, HOLE_RADIUS * 2, on=[(x - OUTER_WIDTH / 2, HOLE_CENTER_Y - OUTER_LENGTH / 2) for x in HOLE_CENTERS_X])