import sand3d as s3d

OUTER_WIDTH = 18.2
OUTER_HEIGHT = 8.5
OUTER_RADIUS = 2.0
INNER_WIDTH = 12.2
INNER_HEIGHT = 4.6
INNER_RADIUS = 0.35
DEPTH = 13.0

outer = s3d.extrude("outer", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT, r=OUTER_RADIUS), DEPTH)
inner = s3d.extrude("inner", s3d.rect(INNER_WIDTH, INNER_HEIGHT, r=INNER_RADIUS), DEPTH)
s3d.cut(outer, inner)