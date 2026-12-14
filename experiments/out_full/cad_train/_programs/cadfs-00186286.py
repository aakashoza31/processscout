import sand3d as s3d

HALF_WIDTH = 25.4
CORNER_OFFSET = 19.05
CORNER_RADIUS = HALF_WIDTH - CORNER_OFFSET
DEPTH = 50.8
END_FILLET_RADIUS = 5.08

prism = s3d.extrude("RoundedSquarePrism", s3d.rect(2 * HALF_WIDTH, 2 * HALF_WIDTH, r=CORNER_RADIUS), DEPTH)
s3d.fillet(prism, END_FILLET_RADIUS, edges="top bottom")