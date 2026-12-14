import sand3d as s3d

BODY_WIDTH = 50.2
BODY_LENGTH = 135.1
BODY_HEIGHT = 75.0
OPENING_WIDTH = 26.2
OPENING_LENGTH = 40.1
FILLET_RADIUS = 5.0

body = s3d.box("ParametricBody", BODY_WIDTH, BODY_LENGTH, BODY_HEIGHT)
opening = s3d.at(s3d.box("Opening", OPENING_WIDTH, OPENING_LENGTH, BODY_HEIGHT + 2 * FILLET_RADIUS), y=-BODY_HEIGHT / 2)
s3d.cut(body, opening)
s3d.fillet(body, FILLET_RADIUS, edges="all")