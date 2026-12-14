import sand3d as s3d

OUTER_WIDTH = 80
OUTER_DEPTH = 50
OUTER_HEIGHT = 20
INNER_WIDTH = 76
INNER_DEPTH = 46
INNER_HEIGHT = 16

outer = s3d.box("outer", OUTER_WIDTH, OUTER_DEPTH, OUTER_HEIGHT)
s3d.pocket(outer, s3d.rect(INNER_WIDTH, INNER_DEPTH), depth=INNER_HEIGHT, on=outer.face("bottom"))