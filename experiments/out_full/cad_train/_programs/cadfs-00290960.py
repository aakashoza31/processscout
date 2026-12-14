import sand3d as s3d

OUTER_HALF_WIDTH = 100.27
OUTER_HALF_HEIGHT = 59.02
PLATE_DEPTH = 25.4
WALL_THICKNESS = 2.54
OUTER_CORNER_RADIUS = 7.0
ROUND_HOLE_RADIUS = 29.63
SMALL_HOLE_X_MIN = -89.22
SMALL_HOLE_X_MAX = -75.74
SMALL_HOLE_Y_MIN = 15.64
SMALL_HOLE_Y_MAX = 42.03

plate = s3d.extrude("plate", s3d.rect(2 * OUTER_HALF_WIDTH, 2 * OUTER_HALF_HEIGHT, r=OUTER_CORNER_RADIUS), PLATE_DEPTH)
s3d.hole(plate, 2 * ROUND_HOLE_RADIUS)
small_hole_width = SMALL_HOLE_X_MAX - SMALL_HOLE_X_MIN
small_hole_height = SMALL_HOLE_Y_MAX - SMALL_HOLE_Y_MIN
small_hole_center_x = (SMALL_HOLE_X_MIN + SMALL_HOLE_X_MAX) / 2
small_hole_center_y = (SMALL_HOLE_Y_MIN + SMALL_HOLE_Y_MAX) / 2
s3d.pocket(plate, s3d.rect(small_hole_width, small_hole_height), depth=PLATE_DEPTH, on=s3d.Frame((small_hole_center_x, small_hole_center_y, PLATE_DEPTH)))