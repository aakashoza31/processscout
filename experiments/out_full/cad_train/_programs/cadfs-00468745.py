import sand3d as s3d

LEFT_X = -100
RIGHT_X = 100
ARC_START_X = 60
TOP_Y = 25
BOTTOM_Y = -25
ARC_END_Y = 15
DEPTH = 10
ARC_RADIUS = RIGHT_X - ARC_START_X
PROFILE = s3d.poly([(LEFT_X, BOTTOM_Y), (ARC_START_X, BOTTOM_Y), s3d.arc(center=(ARC_START_X, ARC_END_Y), r=ARC_RADIUS, start=-90, end=0), (RIGHT_X, TOP_Y), (LEFT_X, TOP_Y)])
PART = s3d.extrude("ExtrudedProfile", PROFILE, DEPTH)