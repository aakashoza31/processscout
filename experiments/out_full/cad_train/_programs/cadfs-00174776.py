import sand3d as s3d

WIDTH = 48.26
HEIGHT = 38.10
DEPTH = 15.24
WALL = 0.254
LARGE_HOLE_DIAMETER = 6.858
SMALL_HOLE_DIAMETER = 5.08
LARGE_HOLE_X = -16.383
SMALL_HOLE_X = 0.0
SLOT_LEFT = 12.192
SLOT_RIGHT = 20.32
SLOT_WIDTH = SLOT_RIGHT - SLOT_LEFT
SLOT_HEIGHT = 3.048
SLOT_CENTER_X = (SLOT_LEFT + SLOT_RIGHT) / 2
SLOT_CENTER_Z = 4.826

body = s3d.box("body", WIDTH, HEIGHT, DEPTH)
cavity_overrun = WALL * 4
cavity_width = WIDTH / 2 + cavity_overrun - (-WIDTH / 2 + WALL)
cavity_depth = DEPTH - WALL + cavity_overrun
cavity = s3d.box("cavity", cavity_width, HEIGHT - 2 * WALL, cavity_depth)
s3d.at(cavity, x=(WALL + cavity_overrun) / 2, z=-cavity_overrun / 2)
s3d.cut(body, cavity)
slot = s3d.box("slot_tool", SLOT_WIDTH, WALL * 4, SLOT_HEIGHT)
s3d.at(slot, x=SLOT_CENTER_X, y=HEIGHT / 2, z=SLOT_CENTER_Z - SLOT_HEIGHT / 2)
s3d.cut(body, slot)