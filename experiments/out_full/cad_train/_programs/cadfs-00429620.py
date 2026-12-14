import sand3d as s3d
SHAFT_RADIUS = 31.75
SHAFT_LENGTH = 279.4
FLANGE_RADIUS = 50.8
FLANGE_THICKNESS = 25.4
TOP_FLANGE_RADIUS = 40.64
TOP_FLANGE_THICKNESS = 12.7
LUG_WIDTH = 76.59
LUG_HEIGHT = 27.65
LUG_DEPTH = 7.62
BUTTON_RADIUS = 8.89
BUTTON_DEPTH = 5.08
LUG_Z = 113.02
body = s3d.cylinder("shaft", SHAFT_RADIUS * 2, SHAFT_LENGTH)
lower = s3d.at(s3d.cylinder("lower flange", FLANGE_RADIUS * 2, FLANGE_THICKNESS), z=SHAFT_LENGTH-FLANGE_THICKNESS)
upper = s3d.at(s3d.cylinder("upper flange", TOP_FLANGE_RADIUS * 2, TOP_FLANGE_THICKNESS), z=SHAFT_LENGTH)
s3d.join(body, lower, upper)
lug = s3d.box("front lug", LUG_HEIGHT, LUG_DEPTH + 1, LUG_WIDTH)
lug = s3d.at(lug, y=-(SHAFT_RADIUS + LUG_DEPTH/2 - 0.5), z=LUG_Z-LUG_WIDTH/2)
s3d.join(body, lug)
button = s3d.cylinder("front button", BUTTON_RADIUS*2, BUTTON_DEPTH)
button = s3d.at(button, rx=90, y=-(SHAFT_RADIUS + LUG_DEPTH + BUTTON_DEPTH/2), z=LUG_Z)
s3d.join(body, button)