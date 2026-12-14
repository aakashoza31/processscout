import sand3d as s3d

OUTER_WIDTH = 203.2
OUTER_HEIGHT = 101.6
OUTER_DEPTH = 101.6
INNER_WIDTH = 152.4
INNER_HEIGHT = 76.2
CUT_DEPTH = 76.2

body = s3d.box("Body", OUTER_WIDTH, OUTER_HEIGHT, OUTER_DEPTH)
opening = s3d.Frame((0, OUTER_HEIGHT / 2, (OUTER_DEPTH - CUT_DEPTH) + INNER_HEIGHT / 2), normal=(0, 1, 0), up=(0, 0, 1))
s3d.pocket(body, s3d.rect(INNER_WIDTH, INNER_HEIGHT), depth=CUT_DEPTH, on=opening)