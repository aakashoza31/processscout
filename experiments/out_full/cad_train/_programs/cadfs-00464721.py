import sand3d as s3d

TOP_Y = 63.61
BOTTOM_Y = -63.2
RIGHT_X = 35.15
LEFT_X = -35.38
DEPTH = 28.702

PROFILE_WIDTH = RIGHT_X - LEFT_X
PROFILE_HEIGHT = TOP_Y - BOTTOM_Y
PROFILE_CENTER_Y = (TOP_Y + BOTTOM_Y) / 2

part = s3d.extrude("ExtrudedProfile", s3d.poly([(0, TOP_Y), (RIGHT_X, 0), (0, BOTTOM_Y), (LEFT_X, 0)]), DEPTH)
part = s3d.at(part, y=PROFILE_CENTER_Y)