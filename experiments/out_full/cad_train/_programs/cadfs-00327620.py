import sand3d as s3d

OUTER_RADIUS = 23.35
INNER_WALL_RADIUS = 21.85
BORE_RADIUS = 7.5
BASE_THICKNESS = 3.0
TOTAL_HEIGHT = 15.0
WALL_HEIGHT = TOTAL_HEIGHT - BASE_THICKNESS
NOTCH_HALF_WIDTH = 6.0
NOTCH_Y_INNER = -18.79
NOTCH_Y_OUTER = -25.6
NOTCH_DEPTH = 9.0

base = s3d.cylinder("base", 2 * OUTER_RADIUS, BASE_THICKNESS)
wall = s3d.tube("wall", 2 * OUTER_RADIUS, 2 * INNER_WALL_RADIUS, WALL_HEIGHT)
wall = s3d.at(wall, z=BASE_THICKNESS)
s3d.join(base, wall)
s3d.hole(base, 2 * BORE_RADIUS, depth=TOTAL_HEIGHT + 2)
notch_y_size = NOTCH_Y_INNER - NOTCH_Y_OUTER
notch_bottom = TOTAL_HEIGHT - NOTCH_DEPTH
notch_height = NOTCH_DEPTH + 1.0
notch_center_y = (NOTCH_Y_INNER + NOTCH_Y_OUTER) / 2.0
notch = s3d.box("wall opening", 2 * NOTCH_HALF_WIDTH, notch_y_size, notch_height)
notch = s3d.at(notch, y=notch_center_y, z=notch_bottom)
s3d.cut(base, notch)