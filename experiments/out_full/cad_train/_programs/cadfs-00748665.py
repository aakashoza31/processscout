import sand3d as s3d

OUTER_WIDTH = 2 * 21.55
OUTER_HEIGHT = 2 * 8.85
INNER_WIDTH = 2 * 19.3
INNER_HEIGHT = 2 * 6.6
DEPTH = 7
POCKET_DEPTH = 5
OFFSET = 25.4

body = s3d.extrude("Rectangular recessed solid", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT), DEPTH)
s3d.pocket(body, s3d.rect(INNER_WIDTH, INNER_HEIGHT), depth=POCKET_DEPTH, on=body.face("bottom"))