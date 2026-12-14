import sand3d as s3d

RADIUS = 5
HEIGHT = 2
HOLE_DIAMETER = 2
RECT_WIDTH = 2
RECT_LENGTH = 4
POCKET_DEPTH = 1

body = s3d.cylinder("body", RADIUS * 2, HEIGHT)
s3d.hole(body, HOLE_DIAMETER)
s3d.pocket(body, s3d.rect(RECT_WIDTH, RECT_LENGTH), depth=POCKET_DEPTH, on=body.face("top"))