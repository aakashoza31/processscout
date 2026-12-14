import sand3d as s3d

OUTER_RADIUS = 4.0
BODY_DEPTH = 23.0
SLOT_HALF_WIDTH = 0.25
SLOT_HALF_LENGTH = 5.65
SLOT_DEPTH = 1.0

body = s3d.cylinder("Body", 2 * OUTER_RADIUS, BODY_DEPTH)
s3d.pocket(body, s3d.rect(2 * SLOT_HALF_WIDTH, 2 * SLOT_HALF_LENGTH), depth=SLOT_DEPTH, on=body.face("top"))