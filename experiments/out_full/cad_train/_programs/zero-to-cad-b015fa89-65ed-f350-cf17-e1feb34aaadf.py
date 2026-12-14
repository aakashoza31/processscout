import sand3d as s3d

BOX_WIDTH = 10
BOX_DEPTH = 10
BOX_HEIGHT = 10
OPENING_WIDTH = 4
OPENING_HEIGHT = 4
CUT_DEPTH = 2

body = s3d.box("Body", BOX_WIDTH, BOX_DEPTH, BOX_HEIGHT)
s3d.pocket(body, s3d.rect(OPENING_WIDTH, OPENING_HEIGHT), depth=CUT_DEPTH, on=body.face("side").turn(ry=90).move(z=BOX_HEIGHT / 2))