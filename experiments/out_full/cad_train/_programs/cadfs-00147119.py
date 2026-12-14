import sand3d as s3d

BODY_LENGTH = 45.0
BODY_WIDTH = 10.0
BODY_DEPTH = 15.0
POCKET_LENGTH = 3.0
POCKET_WIDTH = 2.0
POCKET_DEPTH = 5.0

body = s3d.box("Body", BODY_LENGTH, BODY_WIDTH, BODY_DEPTH)
s3d.pocket(body, s3d.rect(POCKET_LENGTH, POCKET_WIDTH), depth=POCKET_DEPTH, on=s3d.grid(4, 1, 9, on=body.face("top")))