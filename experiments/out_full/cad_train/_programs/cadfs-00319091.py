import sand3d as s3d

OUTER_LEFT = -42.2
OUTER_RIGHT = 9.17
OUTER_BOTTOM = -51.18
OUTER_TOP = 41.82
WALL = 6.35
DEPTH = 25.4
HOLE_CENTER_X = -16.52
HOLE_CENTER_Y = -47.93
HOLE_RADIUS = 3.26
SLOT_LEFT = -21.58
SLOT_RIGHT = -10.69
SLOT_BOTTOM = 38.19
SLOT_TOP = 39.34

OUTER_WIDTH = OUTER_RIGHT - OUTER_LEFT
OUTER_HEIGHT = OUTER_TOP - OUTER_BOTTOM
CORNER_RADIUS = WALL
CENTER_X = (OUTER_LEFT + OUTER_RIGHT) / 2
CENTER_Y = (OUTER_BOTTOM + OUTER_TOP) / 2

frame = s3d.extrude("Frame", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT, r=CORNER_RADIUS), DEPTH)
s3d.hole(frame, HOLE_RADIUS * 2, on=(HOLE_CENTER_X - CENTER_X, HOLE_CENTER_Y - CENTER_Y))
opening = s3d.extrude("Opening", s3d.rect(OUTER_WIDTH - 2 * WALL, OUTER_HEIGHT - 2 * WALL), DEPTH + 4)
s3d.at(opening, x=0, y=0, z=-2)
s3d.cut(frame, opening)
slot_width = SLOT_RIGHT - SLOT_LEFT
slot_height = SLOT_TOP - SLOT_BOTTOM
slot_x = (SLOT_LEFT + SLOT_RIGHT) / 2 - CENTER_X
slot_y = (SLOT_BOTTOM + SLOT_TOP) / 2 - CENTER_Y
slot = s3d.extrude("UpperSlot", s3d.rect(slot_width, slot_height), DEPTH + 4)
s3d.at(slot, x=slot_x, y=slot_y, z=-2)
s3d.cut(frame, slot)
