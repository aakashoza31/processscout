import sand3d as s3d

OUTER_WIDTH = 125
OUTER_HEIGHT = 100
INNER_WIDTH = 67
INNER_HEIGHT = 57
DEPTH = 5

frame = s3d.extrude("RectangularFrame", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT), DEPTH)
s3d.pocket(frame, s3d.rect(INNER_WIDTH, INNER_HEIGHT), depth=DEPTH, on=frame.face("top"))