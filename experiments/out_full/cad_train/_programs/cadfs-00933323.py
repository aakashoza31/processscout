import sand3d as s3d
SHAFT_RADIUS = 6.35
FLANGE_RADIUS = 15.875
SHAFT_LENGTH = 50.8
FLANGE_THICKNESS = 3.81
PLANE_OFFSET = 25.4

flange = s3d.cylinder("flange", FLANGE_RADIUS * 2, FLANGE_THICKNESS)
shaft = s3d.at(s3d.cylinder("shaft", SHAFT_RADIUS * 2, SHAFT_LENGTH - FLANGE_THICKNESS), z=FLANGE_THICKNESS)
s3d.join(flange, shaft)
