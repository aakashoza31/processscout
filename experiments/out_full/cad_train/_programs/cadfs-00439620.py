import sand3d as s3d

BODY_LENGTH = 127.0
BODY_DEPTH = 88.9
BODY_HEIGHT = 38.1
SLOT_WIDTH = 44.18
SLOT_DEPTH = 12.954
SLOT_FLOOR = 22.86
CIRCLE_DIAMETER = 79.7
CIRCLE_DEPTH = 22.86

body = s3d.extrude("Part", s3d.rect(BODY_LENGTH, BODY_DEPTH), BODY_HEIGHT)
s3d.pocket(body, s3d.rect(SLOT_WIDTH, SLOT_DEPTH), depth=BODY_HEIGHT - SLOT_FLOOR, on=body.face("top").move(x=3.25, y=22.29))
s3d.hole(body, CIRCLE_DIAMETER, depth=CIRCLE_DEPTH, on=body.face("top").move(x=-13.36, y=-2.7))