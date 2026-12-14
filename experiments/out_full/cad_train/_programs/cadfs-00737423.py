import sand3d as s3d

OUTER_HALF_WIDTH = 40
OUTER_HALF_DEPTH = 30
INNER_HALF_WIDTH = 35
INNER_HALF_DEPTH = 25
WALL_HEIGHT = 40
HOLE_RADIUS = 2.5
HOLE_SPACING = 25
HOLE_COUNT = 3

body = s3d.extrude("Hollow rectangular body", s3d.rect(2 * OUTER_HALF_WIDTH, 2 * OUTER_HALF_DEPTH), WALL_HEIGHT)
opening = s3d.extrude("opening", s3d.rect(2 * INNER_HALF_WIDTH, 2 * INNER_HALF_DEPTH), WALL_HEIGHT + 2)
s3d.at(opening, z=-1)
s3d.cut(body, opening)
s3d.hole(body, 2 * HOLE_RADIUS, depth=2 * OUTER_HALF_DEPTH + 2, on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING).turn(rx=90))