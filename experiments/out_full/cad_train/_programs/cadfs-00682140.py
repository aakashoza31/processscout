import sand3d as s3d

OUTER_HALF_WIDTH = 20
OUTER_CORNER_RADIUS = 3
INNER_HALF_WIDTH = 18
INNER_CORNER_RADIUS = 1
HEIGHT = 70
BASE_OFFSET = 25

outer = s3d.extrude("Rounded rectangular tube", s3d.rect(2 * OUTER_HALF_WIDTH, 2 * OUTER_HALF_WIDTH, r=OUTER_CORNER_RADIUS), HEIGHT)
tube = s3d.shell(outer, OUTER_HALF_WIDTH - INNER_HALF_WIDTH, open="top bottom")