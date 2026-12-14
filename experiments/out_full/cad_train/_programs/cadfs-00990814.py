import sand3d as s3d

SHAFT_RADIUS = 4.826
FLANGE_RADIUS = 6.49
SHAFT_LENGTH = 300.0
FLANGE_THICKNESS = 1.016

shaft = s3d.cylinder("shaft", 2 * SHAFT_RADIUS, SHAFT_LENGTH)
flange = s3d.at(s3d.cylinder("flange", 2 * FLANGE_RADIUS, FLANGE_THICKNESS), z=SHAFT_LENGTH)
s3d.join(shaft, flange)