import sand3d as s3d

MAIN_RADIUS = 19.05
MAIN_LENGTH = 133.35
FLANGE_RADIUS = 26.9875
FLANGE_THICKNESS = 5.08
HOLE_RADIUS = 3.302
HOLE_AXIS_POSITION = 56.769
CUTTER_LENGTH = 76.2

body = s3d.at(s3d.cylinder("Body", MAIN_RADIUS * 2, MAIN_LENGTH), rx=90, y=MAIN_LENGTH / 2)
flange = s3d.at(s3d.cylinder("Flange", FLANGE_RADIUS * 2, FLANGE_THICKNESS), rx=90, y=-MAIN_LENGTH / 2)
s3d.join(body, flange)
s3d.hole(body, HOLE_RADIUS * 2, depth=CUTTER_LENGTH, on=s3d.Frame((0, HOLE_AXIS_POSITION, 0)))