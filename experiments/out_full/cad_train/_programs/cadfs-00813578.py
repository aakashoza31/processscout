import sand3d as s3d

TOP_Y = 20
BOTTOM_Y = -20
LEFT_TOP_X = -30
RIGHT_TOP_X = 10
LEFT_BOTTOM_X = -20
RIGHT_BOTTOM_X = 0
OFFSET = 25
DEPTH = 10

s3d.extrude("Extruded trapezoid", s3d.poly([
    (LEFT_TOP_X - (LEFT_TOP_X + RIGHT_TOP_X) / 2, TOP_Y),
    (RIGHT_TOP_X - (LEFT_TOP_X + RIGHT_TOP_X) / 2, TOP_Y),
    (RIGHT_BOTTOM_X - (LEFT_TOP_X + RIGHT_TOP_X) / 2, BOTTOM_Y),
    (LEFT_BOTTOM_X - (LEFT_TOP_X + RIGHT_TOP_X) / 2, BOTTOM_Y),
]), DEPTH)