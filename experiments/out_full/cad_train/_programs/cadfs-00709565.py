import sand3d as s3d

COLLAR_RADIUS = 9.525
SHAFT_RADIUS = 7.9375
COLLAR_LENGTH = 25.4
SHAFT_LENGTH = 323.85

collar = s3d.cylinder("Collar", COLLAR_RADIUS * 2, COLLAR_LENGTH)
shaft = s3d.at(s3d.cylinder("Shaft", SHAFT_RADIUS * 2, SHAFT_LENGTH), z=COLLAR_LENGTH)
s3d.join(collar, shaft)