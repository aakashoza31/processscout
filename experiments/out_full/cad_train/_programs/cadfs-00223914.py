import sand3d as s3d

OUTER_HALF_LENGTH = 62.27
PLATE_HALF_WIDTH = 27.19
LEFT_OUTER_RADIUS = 27.08
RIGHT_OUTER_RADIUS = 27.13
LEFT_HOLE_RADIUS = 16.55
RIGHT_HOLE_RADIUS = 17.64
PLATE_DEPTH = 19.05
BOSS_HALF_LENGTH = 35.71
BOSS_HALF_WIDTH = 18.52
BOSS_HEIGHT = 38.1
SLOT_HALF_WIDTH = 14.3
SLOT_BOTTOM = 21.32
SLOT_TOP = 60.64
SLOT_SIDE_BOTTOM = 33.27

plate = s3d.box("plate", 2 * OUTER_HALF_LENGTH, 2 * PLATE_HALF_WIDTH, PLATE_DEPTH)
left_end = s3d.at(s3d.cylinder("left end", 2 * LEFT_OUTER_RADIUS, PLATE_DEPTH), x=-OUTER_HALF_LENGTH)
right_end = s3d.at(s3d.cylinder("right end", 2 * RIGHT_OUTER_RADIUS, PLATE_DEPTH), x=OUTER_HALF_LENGTH)
s3d.join(plate, left_end, right_end)
s3d.hole(plate, 2 * LEFT_HOLE_RADIUS, on=(-OUTER_HALF_LENGTH, 0))
s3d.hole(plate, 2 * RIGHT_HOLE_RADIUS, on=(OUTER_HALF_LENGTH, 0))
boss = s3d.at(s3d.box("boss", 2 * BOSS_HALF_LENGTH, 2 * BOSS_HALF_WIDTH, BOSS_HEIGHT), z=PLATE_DEPTH)
s3d.join(plate, boss)
slot_rect = s3d.at(s3d.box("slot upper", 2 * SLOT_HALF_WIDTH, 2 * BOSS_HALF_WIDTH + 2, SLOT_TOP - SLOT_SIDE_BOTTOM + 2), z=SLOT_SIDE_BOTTOM - 1)
slot_round = s3d.at(s3d.cylinder("slot bottom", 2 * SLOT_HALF_WIDTH, 2 * BOSS_HALF_WIDTH + 2), z=SLOT_SIDE_BOTTOM, rx=90)
s3d.cut(plate, slot_rect, slot_round)