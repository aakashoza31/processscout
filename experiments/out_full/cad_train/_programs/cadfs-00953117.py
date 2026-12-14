import sand3d as s3d

HALF_SIDE = 10.0
SLOT_HALF_WIDTH = 5.0
HOLE_RADIUS = 2.5
BODY_HEIGHT = 20.0
POST_HEIGHT = 10.0

body = s3d.extrude("Body", s3d.rect(2 * HALF_SIDE, 2 * HALF_SIDE), BODY_HEIGHT)
s3d.pocket(body, s3d.rect(SLOT_HALF_WIDTH, 2 * SLOT_HALF_WIDTH), depth=BODY_HEIGHT, on=body.face("top").move(x=-SLOT_HALF_WIDTH / 2))
s3d.hole(body, 2 * HOLE_RADIUS, on=(SLOT_HALF_WIDTH, SLOT_HALF_WIDTH))
post = s3d.at(s3d.cylinder("Post", 2 * HOLE_RADIUS, POST_HEIGHT), x=SLOT_HALF_WIDTH, y=-SLOT_HALF_WIDTH, z=BODY_HEIGHT)
