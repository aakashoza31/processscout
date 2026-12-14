import sand3d as s3d

HALF_WIDTH = 19.05
WIDTH = 2 * HALF_WIDTH
CORNER_RADIUS = 5.08
HEIGHT = 203.2

prism = s3d.extrude("RoundedPrism", s3d.rect(WIDTH, WIDTH, r=CORNER_RADIUS), HEIGHT)