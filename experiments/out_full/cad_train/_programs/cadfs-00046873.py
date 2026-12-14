import sand3d as s3d

OUTER_HALF_WIDTH = 10.0
INNER_HALF_WIDTH = 8.6
HEIGHT = 10.0
OUTER_CORNER_RADIUS = 2.1
INNER_CORNER_RADIUS = 0.7
QUARTER_SEGMENTS = 16

outer = s3d.extrude("outer frame", s3d.rect(2 * OUTER_HALF_WIDTH, 2 * OUTER_HALF_WIDTH, r=OUTER_CORNER_RADIUS), HEIGHT)
inner = s3d.extrude("inner opening", s3d.rect(2 * INNER_HALF_WIDTH, 2 * INNER_HALF_WIDTH, r=INNER_CORNER_RADIUS), HEIGHT)
frame = s3d.cut(outer, inner)