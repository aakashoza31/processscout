import sand3d as s3d

OUTER_HALF_X = 50.58
OUTER_HALF_Y = 62.22
INNER_HALF_X = 46.35
INNER_HALF_Y = 57.99
WALL_HEIGHT = 50.0
FLOOR_THICKNESS = 2.0
SHELF_THICKNESS = 12.0
SHELF_CENTER_Z = 25.0
SHELF_X_MIN = -109.17
SHELF_X_MAX = 56.73
SHELF_Y_MIN = -6.58
SHELF_Y_MAX = 31.36

outer = s3d.box("enclosure", 2 * OUTER_HALF_X, 2 * OUTER_HALF_Y, WALL_HEIGHT)
cavity = s3d.at(s3d.box("cavity", 2 * INNER_HALF_X, 2 * INNER_HALF_Y, WALL_HEIGHT), z=FLOOR_THICKNESS)
enclosure = s3d.cut(outer, cavity)
shelf = s3d.at(s3d.box("shelf", SHELF_X_MAX - SHELF_X_MIN, SHELF_Y_MAX - SHELF_Y_MIN, SHELF_THICKNESS), x=(SHELF_X_MIN + SHELF_X_MAX) / 2, y=(SHELF_Y_MIN + SHELF_Y_MAX) / 2, z=SHELF_CENTER_Z - SHELF_THICKNESS / 2)
part = s3d.join(enclosure, shelf)
s3d.transform(part, x=-((SHELF_X_MIN + SHELF_X_MAX) / 2), y=0)
