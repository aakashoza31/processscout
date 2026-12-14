import sand3d as s3d

WIDTH = 250
HEIGHT = 180
DEPTH = 50
EDGE_RADIUS = 10
POCKET_WIDTH = 60
POCKET_HEIGHT = 20
POCKET_OFFSET = 20
POCKET_DEPTH = 2
BEVEL_SEGMENTS = 8

body = s3d.extrude("Body", s3d.rect(WIDTH, HEIGHT), DEPTH, on=s3d.Frame((0, -DEPTH / 2, HEIGHT / 2), normal=(0, 1, 0), up=(0, 0, 1)))
s3d.fillet(body, EDGE_RADIUS, edges="top")
s3d.pocket(body, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), depth=POCKET_DEPTH, on=body.face("top").move(y=POCKET_OFFSET))