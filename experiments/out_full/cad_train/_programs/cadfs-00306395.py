import sand3d as s3d

WIDTH = 180.0
HEIGHT = 80.0
DEPTH = 85.0
LEFT_X = -85.28
RIGHT_X = 94.72
BOTTOM_Y = -28.01
TOP_Y = 51.99
BEAM_BOTTOM = 25.29
BEAM_TOP = 31.8
UPPER_CUT_BOTTOM = 31.8
UPPER_CUT_TOP = 46.07
LEFT_INNER_TOP = -67.7
LEFT_INNER_BOTTOM = -38.34
RIGHT_INNER_TOP = 76.7
RIGHT_INNER_BOTTOM = 46.69
UPPER_SLOT_LEFT = -74.71
UPPER_SLOT_RIGHT = 83.65
CX = (LEFT_X + RIGHT_X) / 2
CY = (BOTTOM_Y + TOP_Y) / 2

part = s3d.extrude("Part", s3d.rect(WIDTH, HEIGHT), DEPTH)
lower_profile = s3d.poly([(LEFT_INNER_BOTTOM-CX, BOTTOM_Y-1-CY), (RIGHT_INNER_BOTTOM-CX, BOTTOM_Y-1-CY), (RIGHT_INNER_TOP-CX, BEAM_BOTTOM-CY), (LEFT_INNER_TOP-CX, BEAM_BOTTOM-CY)])
lower_tool = s3d.at(s3d.extrude("Lower opening tool", lower_profile, DEPTH+2), z=-1)
part = s3d.cut(part, lower_tool)
upper_profile = s3d.poly([(UPPER_SLOT_LEFT-CX, UPPER_CUT_BOTTOM-CY), (UPPER_SLOT_RIGHT-CX, UPPER_CUT_BOTTOM-CY), (UPPER_SLOT_RIGHT-CX, UPPER_CUT_TOP-CY), (UPPER_SLOT_LEFT-CX, UPPER_CUT_TOP-CY)])
upper_tool = s3d.at(s3d.extrude("Upper opening tool", upper_profile, DEPTH+2), z=-1)
part = s3d.cut(part, upper_tool)