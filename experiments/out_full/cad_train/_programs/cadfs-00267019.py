import sand3d as s3d

OUTER_WIDTH = 18
WALL_THICKNESS = 1
INNER_WIDTH = OUTER_WIDTH - 2 * WALL_THICKNESS
HEIGHT = 80
CAVITY_DEPTH = 25

prism = s3d.extrude("SquareHollowPrism", s3d.rect(OUTER_WIDTH, OUTER_WIDTH), HEIGHT)
s3d.pocket(prism, s3d.rect(INNER_WIDTH, INNER_WIDTH), depth=CAVITY_DEPTH, on=prism.face("top"))