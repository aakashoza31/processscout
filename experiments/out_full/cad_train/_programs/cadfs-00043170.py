import sand3d as s3d

SHAFT_RADIUS = 12.7
FLANGE_RADIUS = 19.05
SHAFT_LENGTH = 50.8
FLANGE_THICKNESS = 3.175

flange = s3d.cylinder("flange", FLANGE_RADIUS * 2, FLANGE_THICKNESS)
shaft = s3d.at(s3d.cylinder("shaft", SHAFT_RADIUS * 2, SHAFT_LENGTH - FLANGE_THICKNESS / 2), z=FLANGE_THICKNESS)
s3d.join(flange, shaft)