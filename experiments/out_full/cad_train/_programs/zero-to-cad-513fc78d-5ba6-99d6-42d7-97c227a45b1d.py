import sand3d as s3d

BASE_WIDTH = 70
BASE_HEIGHT = 45
BASE_THICKNESS = 8
WALL_THICKNESS = 2
KNOB_RADIUS = 12
KNOB_HEIGHT = 15
NUB_RADIUS = 8
NUB_DEPTH = 4
CHAMFER_SIZE = 1
FILLET_RADIUS = 1.5
HOLE_DIAMETER = 3
HOLE_ROWS = 2
HOLE_COLS = 2
HOLE_SPACING_X = 15
HOLE_SPACING_Y = 12
HOLE_OFFSET_X = 12
HOLE_OFFSET_Y = 10

base = s3d.extrude("base", s3d.rect(BASE_WIDTH, BASE_HEIGHT, r=FILLET_RADIUS), BASE_THICKNESS, taper=CHAMFER_SIZE)
s3d.hole(base, HOLE_DIAMETER)
# Hole centers are (-21, -6) and (-6, 6) offsets about their array center.
# Source array center is (-21, -6), hence the actual centers are shifted by half pitch.
frames = s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y).move(x=-BASE_WIDTH/2 + WALL_THICKNESS + HOLE_OFFSET_X - HOLE_SPACING_X/2, y=-BASE_HEIGHT/2 + WALL_THICKNESS + HOLE_OFFSET_Y - HOLE_SPACING_Y/2)
s3d.hole(base, HOLE_DIAMETER, on=frames)
knob = s3d.at(s3d.cylinder("knob", 2 * KNOB_RADIUS, KNOB_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, knob)
s3d.hole(base, 2 * NUB_RADIUS, depth=NUB_DEPTH, on=s3d.Frame((0, 0, BASE_THICKNESS + KNOB_HEIGHT)))