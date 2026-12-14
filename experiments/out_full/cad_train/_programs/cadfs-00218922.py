import sand3d as s3d

FLANGE_RADIUS = 12.4
FLANGE_THICKNESS = 6.0
SHAFT_WIDTH = 5.0
SHAFT_LENGTH = 50.0
HOLE_RADIUS = 0.75
HOLE_Y = SHAFT_WIDTH / 2

flange = s3d.cylinder("Flange", FLANGE_RADIUS * 2, FLANGE_THICKNESS)
shaft = s3d.at(s3d.box("Shaft", SHAFT_WIDTH, SHAFT_WIDTH, SHAFT_LENGTH), z=FLANGE_THICKNESS)
part = s3d.join(flange, shaft)
s3d.hole(part, HOLE_RADIUS * 2, on=(0, HOLE_Y), depth=FLANGE_THICKNESS + SHAFT_LENGTH)