import sand3d as s3d

LEFT_X = -45.64
RIGHT_X = 40.51
BOTTOM_Y = -21.9
TOP_Y = 27.59
DEPTH = 25.4
CUT_TIP_X = -2.57

WIDTH = RIGHT_X - LEFT_X
HEIGHT = TOP_Y - BOTTOM_Y
CENTER_X = (LEFT_X + RIGHT_X) / 2
CENTER_Y = (BOTTOM_Y + TOP_Y) / 2

# The outline follows the surviving material around the corner cut.
outline = [
    (LEFT_X - CENTER_X, BOTTOM_Y - CENTER_Y),
    (CUT_TIP_X - CENTER_X, TOP_Y - CENTER_Y),
    (RIGHT_X - CENTER_X, TOP_Y - CENTER_Y),
    (RIGHT_X - CENTER_X, BOTTOM_Y - CENTER_Y),
]
part = s3d.extrude("Part", s3d.poly(outline), DEPTH)
