import sand3d as s3d

UPPER_HEIGHT = 19.05
VERTICAL_STEP = 5.08
OUTER_WIDTH = 17.78
INNER_WIDTH = 5.08
LENGTH = 254.0
HOLE_RADIUS = 3.175
HOLE_DEPTH = 25.4

part = s3d.extrude("Bracket", s3d.poly([(0, 0), (0, UPPER_HEIGHT), (-INNER_WIDTH, UPPER_HEIGHT), (-INNER_WIDTH, VERTICAL_STEP), (-OUTER_WIDTH, VERTICAL_STEP), (-OUTER_WIDTH, 0)]), LENGTH)
s3d.hole(part, 2 * HOLE_RADIUS, depth=HOLE_DEPTH, on=s3d.Frame((0, 13.21, 241.3), normal=(1, 0, 0)))
s3d.hole(part, 2 * HOLE_RADIUS, depth=HOLE_DEPTH, on=s3d.Frame((0, 12.62, 114.3), normal=(1, 0, 0)))