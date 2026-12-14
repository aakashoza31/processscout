import sand3d as s3d

HALF_WIDTH = 15.0
HALF_HEIGHT = 5.0
CORNER_RADIUS = 3.0
BODY_HEIGHT = 40.0
HOLE_OFFSET = 10.0
HOLE_RADIUS = 1.5
SLOT_HALF_WIDTH = 1.5
SLOT_DEPTH = 12.0

body = s3d.extrude("Body", s3d.rect(2 * HALF_WIDTH, 2 * HALF_HEIGHT, r=CORNER_RADIUS), BODY_HEIGHT)
s3d.hole(body, 2 * HOLE_RADIUS, on=[(-HOLE_OFFSET, 0), (HOLE_OFFSET, 0)])
s3d.pocket(body, s3d.rect(2 * SLOT_HALF_WIDTH, 2 * HALF_WIDTH), depth=SLOT_DEPTH, on=body.face("bottom"))
s3d.pocket(body, s3d.rect(2 * SLOT_HALF_WIDTH, 2 * HALF_WIDTH), depth=SLOT_DEPTH, on=body.face("top"))