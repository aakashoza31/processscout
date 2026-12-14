import sand3d as s3d

BODY_WIDTH = 63.5
BODY_HEIGHT = 50.8
BODY_DEPTH = 63.5
TOP_SLOT_WIDTH = 12.7
TOP_SLOT_LENGTH = 25.4
TOP_SLOT_DEPTH = 50.8
SIDE_SLOT_WIDTH = 25.4
SIDE_SLOT_LENGTH = 25.4
SIDE_SLOT_DEPTH = 25.4

body = s3d.box("Body", BODY_WIDTH, BODY_HEIGHT, BODY_DEPTH)
s3d.pocket(body, s3d.rect(TOP_SLOT_WIDTH, TOP_SLOT_LENGTH), depth=TOP_SLOT_DEPTH, on=body.face("top").move(x=-13.15, y=12.7))
side = s3d.Frame((BODY_WIDTH / 2, 12.7, 35.89), normal=(1, 0, 0), up=(0, 0, 1))
s3d.pocket(body, s3d.rect(SIDE_SLOT_LENGTH, SIDE_SLOT_WIDTH), depth=SIDE_SLOT_DEPTH, on=side)