import sand3d as s3d

BODY_WIDTH = 44.45
BODY_HEIGHT = 76.2
BODY_DEPTH = 57.15
POCKET_MARGIN = 6.35
POCKET_WIDTH = BODY_WIDTH - 2 * POCKET_MARGIN
POCKET_HEIGHT = 25.4
POCKET_DEPTH = 3.175
CLEARANCE = 0.01

body = s3d.box("Body", BODY_WIDTH, BODY_DEPTH, BODY_HEIGHT)
front = s3d.Frame((0, -BODY_DEPTH / 2, BODY_HEIGHT / 2), normal=(0, -1, 0), up=(0, 0, 1))
back = s3d.Frame((0, BODY_DEPTH / 2, BODY_HEIGHT / 2), normal=(0, 1, 0), up=(0, 0, 1))
s3d.pocket(body, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), depth=POCKET_DEPTH - CLEARANCE, on=[front, back])