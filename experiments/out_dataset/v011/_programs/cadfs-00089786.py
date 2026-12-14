import sand3d as s3d

HALF_WIDTH = 43.08
HEIGHT = 41.88
HALF_DEPTH = 25.0
TRIANGLE_OUTER_RADIUS = 26.85
TRIANGLE_INNER_RADIUS = 12.21
TRIANGLE_HEIGHT = 11.87
TRIANGLE_FILLET = 1.524
LARGE_RECESS_RADIUS = 32.73
SMALL_RECESS_RADIUS = 9.51
RECESS_DEPTH = HALF_DEPTH
SLOT_X_MIN = -25.0
SLOT_X_MAX = -11.47
SLOT_Y_MIN = 12.85
SLOT_Y_MAX = 20.94
SLOT_DEPTH = 25.4
HOLE_X = 37.21
HOLE_Y = 6.14
HOLE_RADIUS = 5.08 / 2
HOLE_DEPTH = 2 * HALF_DEPTH

part = s3d.at(s3d.box("Part", 2 * HALF_WIDTH, 2 * HALF_DEPTH, HEIGHT), rx=-90)
large_tool = s3d.at(s3d.cylinder("Large top recess tool", 2 * LARGE_RECESS_RADIUS, RECESS_DEPTH), y=HEIGHT, z=-RECESS_DEPTH)
s3d.cut(part, large_tool)
tapered_tool = s3d.at(s3d.cone("Tapered top recess tool", 2 * TRIANGLE_OUTER_RADIUS, TRIANGLE_HEIGHT, d2=2 * TRIANGLE_INNER_RADIUS), y=HEIGHT - TRIANGLE_HEIGHT / 2, z=-TRIANGLE_HEIGHT / 2)
s3d.cut(part, tapered_tool)
slot = s3d.at(s3d.box("Side slot tool", SLOT_X_MAX - SLOT_X_MIN, SLOT_Y_MAX - SLOT_Y_MIN, 2 * HALF_DEPTH), x=(SLOT_X_MIN + SLOT_X_MAX) / 2, y=(SLOT_Y_MIN + SLOT_Y_MAX) / 2, z=-HALF_DEPTH)
s3d.cut(part, slot)
s3d.hole(part, 2 * HOLE_RADIUS, on=[s3d.Frame((x, HOLE_Y, -HALF_DEPTH), (0, 1, 0)) for x in (-HOLE_X, HOLE_X)], depth=HOLE_DEPTH)
