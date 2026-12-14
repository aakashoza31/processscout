import sand3d as s3d

BODY_RADIUS = 13.95
BODY_DEPTH = 16.1
SHAFT_RADIUS = 2.5
SHAFT_LENGTH = 15.0
HOLE_RADIUS = 1.5
HOLE_DEPTH = 4.0
RIM_FILLET_RADIUS = 2.0
HOLE_OFFSET_Y = 9.5
HOLE_OFFSET_X = 8.0

body = s3d.cylinder("Body", BODY_RADIUS * 2, BODY_DEPTH)
s3d.fillet(body, RIM_FILLET_RADIUS, edges="bottom")
shaft = s3d.at(s3d.cylinder("Shaft", SHAFT_RADIUS * 2, SHAFT_LENGTH), z=BODY_DEPTH)
s3d.join(body, shaft)
bottom = body.face("bottom")
s3d.hole(body, HOLE_RADIUS * 2, depth=HOLE_DEPTH, on=[bottom.move(y=HOLE_OFFSET_Y), bottom.move(y=-HOLE_OFFSET_Y), bottom.move(x=-HOLE_OFFSET_X), bottom.move(x=HOLE_OFFSET_X)])