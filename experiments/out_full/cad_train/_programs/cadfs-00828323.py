import sand3d as s3d

LEFT_X = -7.5
RIGHT_X = 2.5
INNER_LEFT_X = -6.5
INNER_RIGHT_X = 1.5
BOTTOM_Y = 10
TOP_Y = 70
INNER_TOP_Y = 69
OFFSET = 25
DEPTH = 10

profile = s3d.poly([
    (LEFT_X + 2.5, BOTTOM_Y - 40),
    (LEFT_X + 2.5, TOP_Y - 40),
    (RIGHT_X + 2.5, TOP_Y - 40),
    (RIGHT_X + 2.5, BOTTOM_Y - 40),
    (INNER_RIGHT_X + 2.5, BOTTOM_Y - 40),
    (INNER_RIGHT_X + 2.5, INNER_TOP_Y - 40),
    (INNER_LEFT_X + 2.5, INNER_TOP_Y - 40),
    (INNER_LEFT_X + 2.5, BOTTOM_Y - 40),
])
channel = s3d.extrude("U_channel", profile, DEPTH)