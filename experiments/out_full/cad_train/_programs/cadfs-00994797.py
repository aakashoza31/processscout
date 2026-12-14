import sand3d as s3d

MAIN_WIDTH = 9.8
STEP_Y = -3.2
OUTER_X = 13.9
LEFT_X = -4.1
LOWER_Y = -5.2
BOTTOM_Y = -8.6
BOTTOM_LEFT_X = 0.4
BOTTOM_RIGHT_X = 10.4
EXTRUSION_DEPTH = 18.0
OFFSET_DISTANCE = 25.0
HOLE_RADIUS = 4.0
HOLE_X = 4.9
HOLE_Z_FROM_START = 9.0
CUT_DEPTH = 25.0

part = s3d.extrude("Part", s3d.poly([
    (-4.9, 4.3),
    (MAIN_WIDTH - 4.9, 4.3),
    (MAIN_WIDTH - 4.9, STEP_Y + 4.3),
    (OUTER_X - 4.9, STEP_Y + 4.3),
    (OUTER_X - 4.9, LOWER_Y + 4.3),
    (BOTTOM_RIGHT_X - 4.9, BOTTOM_Y + 4.3),
    (BOTTOM_LEFT_X - 4.9, BOTTOM_Y + 4.3),
    (LEFT_X - 4.9, LOWER_Y + 4.3),
    (LEFT_X - 4.9, STEP_Y + 4.3),
    (-4.9, STEP_Y + 4.3),
]), EXTRUSION_DEPTH)
s3d.hole(part, 2 * HOLE_RADIUS, depth=CUT_DEPTH, on=s3d.Frame((HOLE_X - 4.9, 4.3, EXTRUSION_DEPTH / 2), normal=(0, 1, 0), up=(0, 0, 1)))