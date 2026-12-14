import sand3d as s3d

BLOCK_LENGTH = 127.0
BLOCK_HEIGHT = 63.5
BLOCK_DEPTH = 38.1
CUT_DEPTH = 25.4
CUT_WIDTH = 12.7
CUT_HEIGHT = 38.1

body = s3d.box("Body", BLOCK_LENGTH, BLOCK_HEIGHT, BLOCK_DEPTH)
s3d.pocket(body, s3d.rect(CUT_HEIGHT, CUT_WIDTH), depth=CUT_DEPTH, on=body.face("-X").move(y=0, z=CUT_WIDTH / 2))