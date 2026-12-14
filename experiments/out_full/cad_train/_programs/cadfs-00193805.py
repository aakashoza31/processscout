import sand3d as s3d

INNER_HALF_WIDTH = 10.16
OUTER_HALF_WIDTH = 12.7
DEPTH = 609.6

outer = s3d.extrude("SquareTube", s3d.rect(2 * OUTER_HALF_WIDTH, 2 * OUTER_HALF_WIDTH), DEPTH)
s3d.hole(outer, 2 * INNER_HALF_WIDTH)
