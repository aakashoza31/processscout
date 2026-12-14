import sand3d as s3d

SHAFT_RADIUS = 14.19
FLANGE_RADIUS = 39.24
SHAFT_START = 15.0
SHAFT_DEPTH = 103.5
FLANGE_DEPTH = 15.0
UPPER_START_X = -11.68
UPPER_END_X = 11.64
UPPER_START_Y = 8.12
UPPER_END_Y = 17.96
CHAMFER_WIDTH = 5.0

flange = s3d.cylinder("flange", FLANGE_RADIUS * 2, FLANGE_DEPTH)
s3d.chamfer(flange, CHAMFER_WIDTH, edges="top bottom")
shaft = s3d.at(s3d.cylinder("shaft", SHAFT_RADIUS * 2, SHAFT_DEPTH), z=SHAFT_START)
upper = s3d.at(s3d.box("raised shaft portion", UPPER_END_X - UPPER_START_X, UPPER_END_Y - UPPER_START_Y, SHAFT_DEPTH), x=(UPPER_START_X + UPPER_END_X) / 2, y=(UPPER_START_Y + UPPER_END_Y) / 2, z=SHAFT_START)
s3d.join(flange, shaft, upper)