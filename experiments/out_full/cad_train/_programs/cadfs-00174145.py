import sand3d as s3d

BASE_WIDTH = 150
SPAN = 1250
UPPER_HEIGHT = 900
FIRST_SLOPE_HEIGHT = 828.91
FIRST_UPPER_X = 1194.34
SECOND_START_X = 1350
SECOND_SLOPE_X = 100
SECOND_SLOPE_HEIGHT = 875.26
SECOND_UPPER_LEFT_X = 214.67
SECOND_UPPER_RIGHT_X = 1500
DEPTH = 650
SLOT_OUTER_X = 325
SLOT_INNER_X = 75
SLOT_BOTTOM_Y = 350
SLOT_TOP_Y = 1000

first = s3d.extrude("first", s3d.poly([
    (0, 0), (BASE_WIDTH, 0), (SPAN, FIRST_SLOPE_HEIGHT),
    (SPAN, UPPER_HEIGHT), (FIRST_UPPER_X, UPPER_HEIGHT),
]), DEPTH)
second = s3d.extrude("second", s3d.poly([
    (SECOND_START_X, 0), (SECOND_SLOPE_X, SECOND_SLOPE_HEIGHT),
    (SECOND_SLOPE_X, UPPER_HEIGHT), (SECOND_UPPER_LEFT_X, UPPER_HEIGHT),
    (SECOND_UPPER_RIGHT_X, 0),
]), DEPTH)
s3d.join(first, second)
slots = s3d.extrude("slots", s3d.rect(SLOT_OUTER_X - SLOT_INNER_X, SLOT_TOP_Y - SLOT_BOTTOM_Y), DEPTH * 2, both=True)
slots = s3d.at(slots, x=(SLOT_OUTER_X + SLOT_INNER_X) / 2, y=(SLOT_BOTTOM_Y + SLOT_TOP_Y) / 2)
other_slot = s3d.transform(s3d.copy(slots), mirror="x")
s3d.cut(first, slots, other_slot)
s3d.transform(first, x=-SECOND_UPPER_RIGHT_X / 2, y=-UPPER_HEIGHT / 2)