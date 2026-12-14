import sand3d as s3d

BOX_WIDTH = 10
BOX_DEPTH = 10
BOX_HEIGHT = 5
RECT_WIDTH = 2
RECT_DEPTH = 2
CUT_BLIND = -1

body = s3d.box("mesh", BOX_WIDTH, BOX_DEPTH, BOX_HEIGHT)
s3d.pocket(body, s3d.rect(RECT_WIDTH, RECT_DEPTH), depth=abs(CUT_BLIND), on=body.face("top"))