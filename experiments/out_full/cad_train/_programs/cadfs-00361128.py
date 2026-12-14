import sand3d as s3d

OUTER_WIDTH = 100
OUTER_HEIGHT = 50
OUTER_DEPTH = 25
CUT_WIDTH = 106
CUT_HEIGHT = 44
CUT_DEPTH = 22.1
BOTTOM_THICKNESS = OUTER_DEPTH - CUT_DEPTH
body = s3d.extrude("U_channel", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT), OUTER_DEPTH)
s3d.pocket(body, s3d.rect(CUT_WIDTH, CUT_HEIGHT), depth=CUT_DEPTH, on=body.face("top"))