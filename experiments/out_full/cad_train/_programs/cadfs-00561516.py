import sand3d as s3d

OUTER_WIDTH = 76.2
OUTER_DEPTH = OUTER_WIDTH
OUTER_HEIGHT = 76.2
WALL_THICKNESS = 7.62
OPENING_WIDTH = OUTER_WIDTH - 2 * WALL_THICKNESS
OPENING_HEIGHT = OUTER_HEIGHT - 2 * WALL_THICKNESS

body = s3d.box("Hollow frame", OUTER_WIDTH, OUTER_DEPTH, OUTER_HEIGHT)
cavity = s3d.at(s3d.box("Interior cavity", OPENING_WIDTH, OPENING_WIDTH, OPENING_HEIGHT), z=WALL_THICKNESS)
s3d.cut(body, cavity)
window_x = s3d.at(s3d.box("X side window", WALL_THICKNESS * 3, OPENING_WIDTH, OPENING_HEIGHT), x=OUTER_WIDTH / 2, z=WALL_THICKNESS)
s3d.cut(body, window_x, s3d.at(s3d.copy(window_x), x=-OUTER_WIDTH / 2))
window_y = s3d.at(s3d.box("Y side window", OPENING_WIDTH, WALL_THICKNESS * 3, OPENING_HEIGHT), y=OUTER_DEPTH / 2, z=WALL_THICKNESS)
s3d.cut(body, window_y, s3d.at(s3d.copy(window_y), y=-OUTER_DEPTH / 2))