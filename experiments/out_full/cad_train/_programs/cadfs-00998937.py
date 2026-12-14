import sand3d as s3d

WIDTH = 38.1
HEIGHT = 50.8
DEPTH = 50.8
POCKET_WIDTH = 25.4 - 12.7
POCKET_HEIGHT = 31.75 - 6.35
POCKET_DEPTH = 23.114

body = s3d.extrude("Body", s3d.rect(WIDTH, HEIGHT), DEPTH)
s3d.pocket(body, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), POCKET_DEPTH, on=body.face("top").move(y=-6.35))