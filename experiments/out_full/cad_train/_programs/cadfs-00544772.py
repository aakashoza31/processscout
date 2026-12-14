import sand3d as s3d

WIDTH = 965.2
DEPTH = 635.0
HEIGHT = 1016.0
OPENING_WIDTH = 203.2
OPENING_DEPTH = 101.6
OPENING_CUT_DEPTH = 762.0

body = s3d.box("Body", WIDTH, DEPTH, HEIGHT)
s3d.pocket(body, s3d.rect(OPENING_WIDTH, OPENING_DEPTH), depth=OPENING_CUT_DEPTH, on=body.face("top").move(y=228.6))