import sand3d as s3d

LEFT_X = -25.59
RIGHT_X = 19.41
TOP_Y = 12.5
BOTTOM_Y = -10.0
DEPTH = 23.0
SHOULDER_OFFSET = 7.5
BAR_LEFT_X = -19.39
BAR_RIGHT_X = 13.22
BAR_Y = -6.2

part = s3d.extrude("Part", s3d.poly([
    (LEFT_X + SHOULDER_OFFSET, TOP_Y),
    (RIGHT_X - SHOULDER_OFFSET, TOP_Y),
    (RIGHT_X, 5.0),
    (RIGHT_X, BOTTOM_Y),
    (RIGHT_X - 10.0, BOTTOM_Y),
    (BAR_RIGHT_X, BAR_Y),
    (BAR_LEFT_X, BAR_Y),
    (LEFT_X + 10.0, BOTTOM_Y),
    (LEFT_X, BOTTOM_Y),
    (LEFT_X, 5.0),
]), DEPTH)