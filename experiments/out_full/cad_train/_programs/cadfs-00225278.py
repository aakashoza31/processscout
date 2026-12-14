import sand3d as s3d

HALF_WIDTH = 44.4119
HALF_LENGTH = 68.3514
DEPTH = 25.1714
CORNER_RADIUS = 5.08

plate = s3d.extrude("RoundedRectangularSolid", s3d.rect(2 * HALF_WIDTH, 2 * HALF_LENGTH, r=CORNER_RADIUS), DEPTH)
