import sand3d as s3d

OUTER_LENGTH = 250.0
OUTER_WIDTH = 150.0
HEIGHT = 64.0
OPENING_LENGTH = 140.0
OPENING_WIDTH = 123.0
WALL_THICKNESS = 4.0
HOLE_RADIUS = 2.0
HOLE_DEPTH = 25.0
HOLE_COUNT_X = 2
HOLE_COUNT_Y = 2
HOLE_X_OFFSET = 75.0
HOLE_Y_OFFSET = 53.0

body = s3d.extrude("Body", s3d.rect(OUTER_LENGTH, OUTER_WIDTH), HEIGHT)
opening = s3d.extrude("Opening", s3d.rect(OPENING_LENGTH, OPENING_WIDTH), HEIGHT + 2 * WALL_THICKNESS, both=True)
opening = s3d.at(opening, z=HEIGHT / 2)
s3d.cut(body, opening)
s3d.hole(body, 2 * HOLE_RADIUS, depth=HOLE_DEPTH, on=s3d.grid(HOLE_COUNT_X, HOLE_COUNT_Y, 2 * HOLE_X_OFFSET, 2 * HOLE_Y_OFFSET))