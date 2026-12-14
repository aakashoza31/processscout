import sand3d as s3d
OUTER_WIDTH = 196.0
OUTER_HEIGHT = 129.5
INSET = 1.2
THICKNESS = 0.4
frame = s3d.extrude("RectangularFrame", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT), THICKNESS)
s3d.pocket(frame, s3d.rect(OUTER_WIDTH - 2 * INSET, OUTER_HEIGHT - 2 * INSET), depth=THICKNESS)