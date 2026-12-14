import sand3d as s3d

OUTER_HALF_LENGTH = 555
OUTER_HALF_WIDTH = 250
INNER_HALF_LENGTH = 539
INNER_HALF_WIDTH = 234
DEPTH = 20

frame = s3d.extrude("RectangularFrame", s3d.rect(2 * OUTER_HALF_LENGTH, 2 * OUTER_HALF_WIDTH), DEPTH)
s3d.pocket(frame, s3d.rect(2 * INNER_HALF_LENGTH, 2 * INNER_HALF_WIDTH), depth=DEPTH)