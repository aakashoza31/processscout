import sand3d as s3d

BODY_RADIUS = 4
BODY_DEPTH = 14
TOP_HOLE_RADIUS = 1.5
TOP_HOLE_DEPTH = 3.8
SLOT_HALF_WIDTH = 5
SLOT_HALF_HEIGHT = 1
SLOT_DEPTH = 7
CROSS_HOLE_RADIUS = 0.8
CROSS_HOLE_HEIGHT = 5.1
CUTTER_LENGTH = 25

body = s3d.cylinder("Body", 2 * BODY_RADIUS, BODY_DEPTH)
s3d.hole(body, 2 * TOP_HOLE_RADIUS, depth=TOP_HOLE_DEPTH, on=body.face("top"))
s3d.pocket(body, s3d.rect(2 * SLOT_HALF_WIDTH, 2 * SLOT_HALF_HEIGHT), depth=SLOT_DEPTH, on=body.face("bottom"))
cross_tool = s3d.at(s3d.cylinder("Cross hole tool", 2 * CROSS_HOLE_RADIUS, CUTTER_LENGTH), z=CROSS_HOLE_HEIGHT, y=CUTTER_LENGTH / 2, rx=90)
s3d.cut(body, cross_tool)