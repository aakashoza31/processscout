import sand3d as s3d

OUTER_WIDTH = 58.46 - (-65.37)
OUTER_DEPTH = 61.3 - (-57.97)
FRAME_DEPTH = 25
BORDER = 20

frame = s3d.extrude("RectangularFrame", s3d.rect(OUTER_WIDTH, OUTER_DEPTH), FRAME_DEPTH)
s3d.pocket(frame, s3d.rect(OUTER_WIDTH - 2 * BORDER, OUTER_DEPTH - 2 * BORDER), depth=FRAME_DEPTH)